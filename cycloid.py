import numpy as np
import matplotlib.pyplot as plt

A = 2  # 半径参数 A/2 就是滚动圆半径,这里随便取 A=2
phi = np.linspace(0, 4 * np.pi, 1000)  # 滚动角,画两个周期方便看清楚

# 论文推导版本:46式 + 51式
x1 = -(A / 2) * (phi + np.sin(phi))
y1 = (A / 2) * (1 + np.cos(phi))

# 教材常见版本:x = a(phi - sin(phi)), y = a(1 - cos(phi))
x2 = (A / 2) * (phi - np.sin(phi))
y2 = (A / 2) * (1 - np.cos(phi))

fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].plot(x1, y1, color='tab:blue')
axes[0].set_title("Eq (46)+(51): y=(A/2)(1+cosφ), x=-(A/2)(φ+sinφ)")
axes[0].set_xlabel("x")
axes[0].set_ylabel("y")
axes[0].axhline(0, color='gray', linewidth=0.5)
axes[0].axvline(0, color='gray', linewidth=0.5)
axes[0].set_aspect('equal')
axes[0].grid(True, alpha=0.3)

axes[1].plot(x2, y2, color='tab:orange')
axes[1].set_title("Standard form: y=(A/2)(1-cosφ), x=(A/2)(φ-sinφ)")
axes[1].set_xlabel("x")
axes[1].set_ylabel("y")
axes[1].axhline(0, color='gray', linewidth=0.5)
axes[1].axvline(0, color='gray', linewidth=0.5)
axes[1].set_aspect('equal')
axes[1].grid(True, alpha=0.3)

plt.show()

