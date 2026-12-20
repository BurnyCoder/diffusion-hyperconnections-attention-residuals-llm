"""Share a weight-free ONNX graph across objectives and seeds for each residual design.

See https://docs.pytorch.org/docs/stable/onnx, https://onnx.ai/onnx/repo-docs/ExternalData.html
and https://onnxruntime.ai/docs/tutorials/web/large-models.html. No optimizer or CUDA kernels
are exported. The trained coefficients come directly from the verified Safetensors payload.
"""

import logging

import onnx
import torch

from .model import Transformer


class BrowserTransformer(Transformer):
    """Reuse the study's FP32 forward pass with an explicit attention mask and no KV cache."""

    def layout(self, ids, mode, cache):
        """All inference modes use contiguous RoPE positions. The caller supplies allowed pairs."""
        return self.phases[:, : ids.shape[1]].unbind(0), self.allowed, None

    def forward(self, tokens, allowed, selected):
        """Prefix mode uses the unpacked sequence and the same causal MSAR filters as AR."""
        self.allowed = allowed
        return super().forward(tokens, "prefix", select=selected)


def externalize(graph, fields):
    """Preserve positional constants and replace every trained tensor with an exact external range."""
    linked = set()
    for tensor in graph.graph.initializer:
        if tensor.name not in fields:
            continue
        description = fields[tensor.name]
        start, stop = description["data_offsets"]
        if (
            list(tensor.dims) != description["shape"]
            or tensor.data_type != onnx.TensorProto.FLOAT
            or len(tensor.raw_data) != stop - start
        ):
            raise ValueError(f"Unexpected parameter representation for {tensor.name}")
        onnx.external_data_helper.set_external_data(tensor, "weights.bin", start, stop - start)
        tensor.ClearField("raw_data")
        linked.add(tensor.name)
    if linked != set(fields):
        raise ValueError(f"Missing exported tensors {set(fields) - linked}")
    # Discard exporter provenance containing local paths, retaining operator names for debugging.
    graph.ClearField("metadata_props")
    graph.graph.ClearField("metadata_props")
    for item in (*graph.graph.node, *graph.graph.value_info, *graph.graph.input, *graph.graph.output):
        item.ClearField("metadata_props")
    for function in graph.functions:
        function.ClearField("metadata_props")
        for item in function.node:
            item.ClearField("metadata_props")


@torch.no_grad()
def build(style, fields, path):
    """Trace dynamic context and readout lengths. Disable constant folding of learned weights."""
    logging.info("Exporting the %s browser graph", style)
    model = BrowserTransformer(style, 17).eval().requires_grad_(False)
    length = torch.export.Dim("context", min=2, max=128)
    count = torch.export.Dim("readouts", min=1, max=32)
    trace = torch.onnx.export(
        model,
        (
            torch.zeros(1, 48, dtype=torch.long),
            torch.ones(48, 48, dtype=torch.bool),
            torch.arange(16)[None],
        ),
        input_names=["tokens", "allowed", "selected"],
        output_names=["logits"],
        dynamic_shapes=({1: length}, {0: length, 1: length}, {1: count}),
        dynamo=True,
        optimize=False,
        opset_version=23,
    )
    graph = trace.model_proto
    externalize(graph, fields)
    path.write_bytes(graph.SerializeToString())
