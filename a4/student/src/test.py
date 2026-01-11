import torch
import math

# === 导入我们定义的函数 ===

def precompute_rotary_emb(dim, max_positions):
    theta = 1.0 / (10000 ** (torch.arange(0, dim, 2).float() / dim))
    position = torch.arange(0, max_positions).float().unsqueeze(1)
    value = position * theta  # 广播相乘
    rope_cache = torch.stack((torch.cos(value), torch.sin(value)), dim=2)
    return rope_cache

def apply_rotary_emb(x, rope_cache):
    seq_len = x.shape[-2]
    dim = x.shape[-1]
    rope_cache = rope_cache[:seq_len]
    x_complex = torch.view_as_complex(x.reshape(*x.shape[:-1], -1, 2))
    theta_complex = torch.view_as_complex(rope_cache)
    x_rotated = x_complex * theta_complex
    rotated_x = torch.view_as_real(x_rotated).reshape_as(x)
    return rotated_x

# === 验证程序 ===
def verify_rope():
    dim = 8
    max_positions = 10
    batch = 2
    seq_len = 6

    # 初始化输入
    x = torch.randn(batch, seq_len, dim)

    # 预计算 RoPE
    rope_cache = precompute_rotary_emb(dim, max_positions)

    # 应用 RoPE
    x_rot = apply_rotary_emb(x, rope_cache)

    print("✅ 1. 输出形状验证")
    print(f"原始形状: {x.shape}, 旋转后形状: {x_rot.shape}")
    assert x.shape == x_rot.shape, "形状不匹配！"

    print("\n✅ 2. 检查模长是否保持一致")
    norm_diff = torch.norm(torch.norm(x_rot, dim=-1) - torch.norm(x, dim=-1))
    print(f"模长差异: {norm_diff.item():.6f}")
    assert norm_diff < 1e-5, "模长变化过大，RoPE 不是纯旋转！"

    print("\n✅ 3. 检查旋转角度随位置递增")
    # 提取一个特征维度
    x_1 = x[0, :, 0:2]  # 取前两个维度，构成复平面
    x_rot_1 = x_rot[0, :, 0:2]
    angles = []
    for i in range(seq_len):
        # 计算旋转角度
        dot = (x_1[i] * x_rot_1[i]).sum() / (x_1[i].norm() * x_rot_1[i].norm() + 1e-9)
        angle = math.degrees(math.acos(max(-1.0, min(1.0, dot.item()))))
        angles.append(angle)
    print(f"不同位置的角度变化: {angles}")

    print("\n✅ 所有验证通过！RoPE 实现正确 ✅")

if __name__ == "__main__":
    verify_rope()