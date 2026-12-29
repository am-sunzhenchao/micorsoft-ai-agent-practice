import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path

# 将项目根目录加入 sys.path，方便复用根目录下的 utils
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from utils.get_completion_base import get_completion
from utils.text_similarity import TextSimilarityUtil

# Prompt
PROMPT = "Generate code for a Python Web API"
TEMPERATURES = (0.1, 0.5, 0.9)
RUNS = 3

# 9 次调用全部并发提交，按 (temperature, run_idx) 保留结果顺序
tasks = [
    (temperature, run_idx)
    for temperature in TEMPERATURES
    for run_idx in range(RUNS)
]
with ThreadPoolExecutor(max_workers=len(tasks)) as executor:
    futures = {
        (temperature, run_idx): executor.submit(
            get_completion, PROMPT, temperature=temperature
        )
        for temperature, run_idx in tasks
    }
    results = {key: future.result() for key, future in futures.items()}

variances = {}
scores = {}
for temperature in TEMPERATURES:
    responses = [results[(temperature, run_idx)] for run_idx in range(RUNS)]

    print(f"=== temperature={temperature} ===")
    for i, response in enumerate(responses, 1):
        print(f"--- 第 {i} 次结果 ---")
        print(response)

    similarities = [
        TextSimilarityUtil.cosine_similarity(responses[i], responses[j])
        for i, j in combinations(range(RUNS), 2)
    ]
    for (i, j), similarity in zip(combinations(range(1, RUNS + 1), 2), similarities):
        print(f"第 {i} 次 vs 第 {j} 次 余弦相似度：{similarity:.4f}")

    avg_sim = statistics.mean(similarities)
    min_sim = min(similarities)
    variance = statistics.pvariance(similarities)
    # 单一综合指标：0.6 主导整体一致性，0.4 惩罚跑偏样本
    score = 0.6 * avg_sim + 0.4 * min_sim
    variances[temperature] = variance
    scores[temperature] = score
    print(f"平均相似度 avg_sim：{avg_sim:.4f}，最小相似度 min_sim：{min_sim:.4f}")
    print(f"余弦相似度方差：{variance:.4f}")
    print(f"综合稳定性得分 score：{score:.4f}\n")

max_var_temperature = max(variances, key=variances.get)
best_score_temperature = max(scores, key=scores.get)
print("三个 temperature 的对比：")
for temperature in TEMPERATURES:
    print(
        f"  temperature={temperature}: 方差={variances[temperature]:.4f}, "
        f"score={scores[temperature]:.4f}"
    )
print(
    f"结论：temperature={max_var_temperature} 的方差最大（{variances[max_var_temperature]:.4f}），"
    "三次输出之间的余弦相似度波动最大；"
    f"按 score = 0.6 * avg_sim + 0.4 * min_sim 判断，temperature={best_score_temperature} "
    f"得分最高（{scores[best_score_temperature]:.4f}），本轮最稳定。"
)

# 默认温度参数下的参考结果（来自一次实际运行）：
# 第 1 次 vs 第 2 次 余弦相似度：0.5208
# 第 1 次 vs 第 3 次 余弦相似度：0.8824
# 第 2 次 vs 第 3 次 余弦相似度：0.4738
