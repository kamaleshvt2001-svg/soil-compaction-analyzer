
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =====================================
# 1. READ THE DATASET
# =====================================

df = pd.read_csv("soil_compaction.csv")

print("\n===== DATASET OVERVIEW =====")
print(df.head())
print(df.info())


# =====================================
# 2. BASIC STATISTICAL ANALYSIS
# =====================================

average_water = df["Water_Content"].mean()
average_density = df["Dry_Density"].mean()

max_density = df["Dry_Density"].max()
min_density = df["Dry_Density"].min()

max_index = df["Dry_Density"].idxmax()
max_sample = df.loc[max_index]

measured_omc = max_sample["Water_Content"]

print("\n===== STATISTICAL ANALYSIS =====")

print("Total samples:", len(df))
print("Average water content:", round(average_water, 2), "%")
print("Average dry density:", round(average_density, 3), "g/cm3")
print("Maximum dry density:", max_density, "g/cm3")
print("Minimum dry density:", min_density, "g/cm3")

print("Sample with maximum density:")
print(max_sample)


# =====================================
# 3. QUADRATIC CURVE FITTING
# =====================================

x = df["Water_Content"].to_numpy()
y = df["Dry_Density"].to_numpy()

coefficients = np.polyfit(x, y, 2)

a, b, c = coefficients

# Estimated OMC: vertex of quadratic curve
estimated_omc = -b / (2 * a)

# Estimated MDD
estimated_mdd = a * estimated_omc**2 + b * estimated_omc + c

print("\n===== CURVE FITTING RESULTS =====")

print("Quadratic coefficient:", a)
print("Linear coefficient:", b)
print("Constant:", c)

print("Estimated OMC:", round(estimated_omc, 3), "%")
print("Estimated MDD:", round(estimated_mdd, 3), "g/cm3")


# =====================================
# 4. PLOT THE SOIL COMPACTION CURVE
# =====================================

x_smooth = np.linspace(x.min(), x.max(), 100)

y_smooth = a * x_smooth**2 + b * x_smooth + c

plt.figure(figsize=(9, 6))

plt.scatter(x, y, label="Experimental data")

plt.plot(x_smooth, y_smooth, label="Quadratic fitted curve")

plt.scatter(
    estimated_omc,
    estimated_mdd,
    color="red",
    label="Estimated peak"
)

plt.xlabel("Water Content (%)")
plt.ylabel("Dry Density (g/cm3)")
plt.title("Soil Compaction Curve")

plt.legend()
plt.grid(True)

plt.savefig("soil_compaction_curve.png", dpi=300)

plt.show()


# =====================================
# 5. GENERATE AUTOMATED REPORT
# =====================================

with open("soil_compaction_report.txt", "w") as file:

    file.write("SOIL COMPACTION ANALYSIS REPORT\n")
    file.write("================================\n\n")

    file.write(f"Total samples: {len(df)}\n")

    file.write(f"Average water content: {average_water:.2f}%\n")

    file.write(f"Average dry density: {average_density:.3f} g/cm3\n")

    file.write(f"Measured MDD: {max_density:.3f} g/cm3\n")

    file.write(f"Measured OMC: {measured_omc:.2f}%\n")

    file.write(f"Estimated MDD: {estimated_mdd:.3f} g/cm3\n")

    file.write(f"Estimated OMC: {estimated_omc:.3f}%\n")

print("\nReport saved successfully!")
print("Graph saved successfully!")
