import sys
sys.path.insert(0, 'src')

import dataset
import random

# 设置随机种子以便复现
random.seed(42)

print("=" * 70)
print("CharCorruptionDataset TEST")
print("=" * 70)

# 1. 加载数据
text = open('wiki.txt', encoding='utf-8').read()
print(f"\n1. Raw data:")
print(f"   Total characters: {len(text):,}")
print(f"   First 100 chars: {text[:100]}")

# 2. 创建数据集
block_size = 128
ds = dataset.CharCorruptionDataset(text, block_size)

print(f"\n2. Dataset info:")
print(f"   Dataset size: {len(ds)}")
print(f"   Block size: {ds.block_size}")
print(f"   Vocab size: {ds.vocab_size}")
print(f"   MASK_CHAR: {ds.MASK_CHAR}")
print(f"   PAD_CHAR: {ds.PAD_CHAR}")

# 3. 测试多个样本
print(f"\n3. Testing samples:")
for i in range(5):
    try:
        x, y = ds[i]
        print(f"\n   Sample {i}:")
        print(f"   - x shape: {x.shape}, dtype: {x.dtype}")
        print(f"   - y shape: {y.shape}, dtype: {y.dtype}")
        print(f"   - x min/max: {x.min().item()}/{x.max().item()}")
        print(f"   - y min/max: {y.min().item()}/{y.max().item()}")
        
        # 解码前 80 个字符
        x_decoded = ''.join([ds.itos[idx.item()] for idx in x[:80]])
        print(f"   - x decoded (first 80): {x_decoded}")
        
        # 检查是否包含 MASK 和 PAD
        has_mask = ds.MASK_CHAR in x_decoded
        has_pad = ds.PAD_CHAR in x_decoded
        print(f"   - Contains MASK (⁇): {has_mask}")
        print(f"   - Contains PAD (□): {has_pad}")
        
        # 检查 x 和 y 的关系（y 应该是 x 错位一位）
        matches = sum(1 for j in range(len(x)-1) if y[j].item() == x[j+1].item())
        print(f"   - x/y alignment check: {matches}/{len(x)-1} matches ({matches/(len(x)-1)*100:.1f}%)")
        
    except Exception as e:
        print(f"   ❌ Sample {i} FAILED: {e}")
        import traceback
        traceback.print_exc()
        break

# 4. 检查数据分布
print(f"\n4. Checking data distribution (100 samples):")
mask_counts = []
pad_counts = []

for i in range(min(100, len(ds))):
    try:
        x, y = ds[i]
        mask_count = sum(1 for idx in x if ds.itos[idx.item()] == ds.MASK_CHAR)
        pad_count = sum(1 for idx in x if ds.itos[idx.item()] == ds.PAD_CHAR)
        mask_counts.append(mask_count)
        pad_counts.append(pad_count)
    except:
        pass

if mask_counts:
    import statistics
    print(f"   MASK chars per sample:")
    print(f"   - Mean: {statistics.mean(mask_counts):.2f}")
    print(f"   - Min: {min(mask_counts)}, Max: {max(mask_counts)}")
    print(f"   PAD chars per sample:")
    print(f"   - Mean: {statistics.mean(pad_counts):.2f}")
    print(f"   - Min: {min(pad_counts)}, Max: {max(pad_counts)}")

# 5. 检查遮蔽长度分布
print(f"\n5. Checking masked content length (100 samples):")
masked_lengths = []

for i in range(min(100, len(ds))):
    try:
        x, y = ds[i]
        x_decoded = ''.join([ds.itos[idx.item()] for idx in x])
        
        # 找到两个 MASK_CHAR 的位置
        parts = x_decoded.split(ds.MASK_CHAR)
        if len(parts) >= 3:
            # parts[2] 包含 masked_content 和 padding
            masked_content = parts[2].replace(ds.PAD_CHAR, '')
            masked_lengths.append(len(masked_content))
    except:
        pass

if masked_lengths:
    import statistics
    print(f"   Masked content length:")
    print(f"   - Mean: {statistics.mean(masked_lengths):.2f}")
    print(f"   - Std: {statistics.stdev(masked_lengths):.2f}")
    print(f"   - Min: {min(masked_lengths)}, Max: {max(masked_lengths)}")
    
    # 检查是否符合 "平均 1/4" 的要求
    # 假设平均文档长度约 128 * 7/8 = 112
    expected_avg = 112 / 4  # 约 28
    actual_avg = statistics.mean(masked_lengths)
    print(f"   - Expected avg: ~{expected_avg:.0f}")
    print(f"   - Actual avg: {actual_avg:.2f}")
    
    if abs(actual_avg - expected_avg) > 10:
        print(f"   ⚠️  WARNING: Masked length deviates significantly from 1/4!")
    else:
        print(f"   ✅ Masked length looks good")

# 6. 完整解码一个样本
print(f"\n6. Full decoded sample (sample 0):")
try:
    x, y = ds[0]
    x_decoded = ''.join([ds.itos[idx.item()] for idx in x])
    y_decoded = ''.join([ds.itos[idx.item()] for idx in y])
    
    print(f"   Input (x):")
    print(f"   {x_decoded}")
    print(f"\n   Target (y):")
    print(f"   {y_decoded}")
    
    # 分析结构
    parts = x_decoded.split(ds.MASK_CHAR)
    print(f"\n   Structure analysis:")
    print(f"   - Num of MASK_CHAR: {x_decoded.count(ds.MASK_CHAR)}")
    if len(parts) >= 3:
        prefix = parts[0]
        suffix = parts[1]
        masked_and_pad = parts[2]
        masked_content = masked_and_pad.replace(ds.PAD_CHAR, '')
        
        print(f"   - Prefix length: {len(prefix)}")
        print(f"   - Suffix length: {len(suffix)}")
        print(f"   - Masked content length: {len(masked_content)}")
        print(f"   - Pad length: {masked_and_pad.count(ds.PAD_CHAR)}")
        
        # 验证总长度
        total = len(prefix) + 1 + len(suffix) + 1 + len(masked_and_pad)
        print(f"   - Total length: {total} (should be {block_size})")
        
        if total != block_size:
            print(f"   ⚠️  WARNING: Total length mismatch!")
        else:
            print(f"   ✅ Total length correct")
    else:
        print(f"   ⚠️  WARNING: Expected 3 parts, got {len(parts)}")
        
except Exception as e:
    print(f"   ❌ Full decode failed: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)

issues = []

# 检查各种问题
if len(ds) < 1000:
    issues.append("Dataset is very small")

if not mask_counts or statistics.mean(mask_counts) != 2:
    issues.append("MASK_CHAR count should be exactly 2 per sample")

if masked_lengths:
    avg_len = statistics.mean(masked_lengths)
    if avg_len < 10 or avg_len > 50:
        issues.append(f"Masked length seems unusual: {avg_len:.2f}")

if issues:
    print("⚠️  Potential issues found:")
    for issue in issues:
        print(f"   - {issue}")
else:
    print("✅ CharCorruptionDataset looks good!")

print("=" * 70)