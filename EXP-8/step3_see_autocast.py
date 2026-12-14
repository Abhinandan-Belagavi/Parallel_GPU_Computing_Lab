
import torch

from lab_common import Net, IN_CH, device

model = Net(IN_CH).to(device)

with torch.autocast(
    "cuda",
    dtype=torch.float16
):

    output = model(
        torch.randn(
            8,
            IN_CH,
            32,
            32,
            device=device
        )
    )

print(
    "Weights are stored in :",
    next(model.parameters()).dtype
)

print(
    "Output is computed in :",
    output.dtype
)
