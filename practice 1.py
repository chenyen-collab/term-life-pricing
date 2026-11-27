benefit = 1_000_000
base_mortality_rates = [0.0010, 0.0012, 0.0014, 0.0016, 0.0018]

base_discount_rate = 0.02
base_mortality_multiplier = 1.00
def price_term_life(benefit, mortality_rates, discount_rate, mortality_multiplier):
    survival = 1.0
    total_benefit_pv = 0.0
    total_premium_pv_per_dollar = 0.0

    for year, base_mortality in enumerate(mortality_rates, start=1):
        # J 欄：情境死亡率
        mortality = base_mortality * mortality_multiplier

        # C 欄是 survival。D、E 欄是死亡機率和預期給付。
        death_probability = survival * mortality
        expected_benefit = death_probability * benefit

        # F、G 欄：死亡給付在年底支付。
        end_discount = 1 / (1 + discount_rate) ** year
        benefit_pv = expected_benefit * end_discount

        # H、I 欄：保費在年初收取。
        start_discount = 1 / (1 + discount_rate) ** (year - 1)
        premium_pv_per_dollar = survival * start_discount

        total_benefit_pv += benefit_pv
        total_premium_pv_per_dollar += premium_pv_per_dollar

        # 算出下一年年初的生存機率。
        survival *= 1 - mortality

    annual_premium = total_benefit_pv / total_premium_pv_per_dollar
    return annual_premium, total_benefit_pv, total_premium_pv_per_dollar

premium, benefit_pv, premium_pv_per_dollar = price_term_life(
    benefit,
    base_mortality_rates,
    base_discount_rate,
    base_mortality_multiplier,
)

print(f"L9  預期死亡給付現值合計：{benefit_pv:,.8f}")
print(f"L10 每 1 元年繳保費的預期現值合計：{premium_pv_per_dollar:.8f}")
print(f"L11 年繳純保費：{premium:,.2f} 元")

discount_rates = [0.01, 0.02, 0.03]
mortality_multipliers = [0.80, 1.00, 1.20]

print("死亡率倍數 | 折現率 1% | 折現率 2% | 折現率 3%")

for multiplier in mortality_multipliers:
    row = []

    for discount_rate in discount_rates:
        scenario_premium, _, _ = price_term_life(
            benefit,
            base_mortality_rates,
            discount_rate,
            multiplier,
        )
        row.append(f"{scenario_premium:,.2f}")

    print(f"{multiplier:.0%} | " + " | ".join(row))

    import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, StrMethodFormatter

discount_rates = [0.01, 0.02, 0.03]

premiums = []
for discount_rate in discount_rates:
    annual_premium, _, _ = price_term_life(
        benefit,
        base_mortality_rates,
        discount_rate,
        1.00,
    )
    premiums.append(annual_premium)

print([f"{premium:,.2f}" for premium in premiums])

mortality_multipliers = [0.80, 1.00, 1.20]

# Windows 上可優先使用微軟正黑體來顯示繁體中文。
plt.rcParams["font.family"] = ["Microsoft JhengHei", "DejaVu Sans"]

fig, ax = plt.subplots(figsize=(8, 4.8))

for multiplier in mortality_multipliers:
    premiums = []

    for discount_rate in discount_rates:
        annual_premium, _, _ = price_term_life(
            benefit,
            base_mortality_rates,
            discount_rate,
            multiplier,
        )
        premiums.append(annual_premium)

    ax.plot(
        discount_rates,
        premiums,
        marker="o",
        label=f"死亡率倍數 {multiplier:.0%}",
    )
ax.set_title("五年期定期壽險年繳純保費敏感度")
ax.set_xlabel("年折現率")
ax.set_ylabel("年繳純保費（元）")

ax.set_xticks(discount_rates)
ax.xaxis.set_major_formatter(PercentFormatter(xmax=1, decimals=0))
ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

ax.legend()
ax.grid(axis="y", alpha=0.3)

fig.tight_layout()
plt.show()