import numpy as np

KERNEL_SIZE = 81
KERNEL_HALF = 40
KERNEL_AREA = KERNEL_SIZE * KERNEL_SIZE

# ================= FILTRO DE BORDES =================
kernelBordes = np.full(KERNEL_AREA, -1.0, dtype=np.float32)
kernelBordes[KERNEL_AREA // 2] = float(KERNEL_AREA - 1)

# ================= FILTRO DE ENFOQUE =================
kernelEnfoque = np.full(KERNEL_AREA, -1.0, dtype=np.float32)
kernelEnfoque[KERNEL_AREA // 2] = float(KERNEL_AREA)

# ================= FILTRO CARTOON =================
kernelCartoon = np.full(KERNEL_AREA, -1.0, dtype=np.float32)
kernelCartoon[KERNEL_AREA // 2] = float(KERNEL_AREA - 1)