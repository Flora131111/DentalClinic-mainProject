import pandas as pd
import matplotlib.pyplot as plt

# =========================
# 1) LOAD DATA
# =========================
file_path = "0f8d7e8c-5861-4c10-81aa-b26660fbfbed.csv"  # <-- ndrysho ketu nese duhet
df = pd.read_csv(file_path)

# Datetime + kolona ndihmese
df["pickup_datetime"] = pd.to_datetime(df["pickup_datetime"], errors="coerce")
df["dropoff_datetime"] = pd.to_datetime(df["dropoff_datetime"], errors="coerce")

df["hour"] = df["pickup_datetime"].dt.hour
df["weekday"] = df["pickup_datetime"].dt.day_name()
df["date"] = df["pickup_datetime"].dt.date

# (opsionale) filter outliers te trip_duration qe te mos prishet grafiku
# p.sh. mbaj vetem 99% me te vogla
dur_q99 = df["trip_duration"].quantile(0.99)
df_clean = df[df["trip_duration"] <= dur_q99].copy()

# =========================
# 2) HISTOGRAM (trip_duration)
# =========================
plt.figure()
plt.hist(df_clean["trip_duration"], bins=60, color="royalblue", edgecolor="black")
plt.title("Histogram - Trip Duration (<=99%)")
plt.xlabel("Trip Duration (sec)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# =========================
# 3) BAR CHART (passenger_count)
# =========================
passenger_counts = df["passenger_count"].value_counts().sort_index()
plt.figure()
plt.bar(passenger_counts.index.astype(str), passenger_counts.values, color="seagreen")
plt.title("Passenger Count Distribution")
plt.xlabel("Passengers")
plt.ylabel("Number of Trips")
plt.tight_layout()
plt.show()

# =========================
# 4) LINE CHART (avg duration by hour)
# =========================
avg_by_hour = df_clean.groupby("hour")["trip_duration"].mean().sort_index()
plt.figure()
plt.plot(avg_by_hour.index, avg_by_hour.values, color="purple", linewidth=2)
plt.title("Average Trip Duration by Hour")
plt.xlabel("Hour of Day")
plt.ylabel("Avg Duration (sec)")
plt.xticks(range(0, 24))
plt.tight_layout()
plt.show()

# =========================
# 5) SCATTER (pickup locations)
# =========================
# (Mund te marresh nje sample qe te jete me i shpejte)
sample = df.sample(n=min(20000, len(df)), random_state=42)

plt.figure()
plt.scatter(sample["pickup_longitude"], sample["pickup_latitude"], s=6, color="crimson", alpha=0.5)
plt.title("Pickup Locations (sample)")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.tight_layout()
plt.show()

# =========================
# 6) BOX PLOT (duration by vendor_id)
# =========================
vendors = sorted(df_clean["vendor_id"].dropna().unique())
data = [df_clean.loc[df_clean["vendor_id"] == v, "trip_duration"].dropna() for v in vendors]

plt.figure()
plt.boxplot(data, labels=[str(v) for v in vendors], patch_artist=True)
plt.title("Trip Duration by Vendor (Box Plot)")
plt.xlabel("Vendor ID")
plt.ylabel("Trip Duration (sec)")
plt.tight_layout()
plt.show()

# =========================
# 7) PIE CHART (store_and_fwd_flag)
# =========================
flag_counts = df["store_and_fwd_flag"].value_counts(dropna=False)
plt.figure()
plt.pie(flag_counts.values, labels=flag_counts.index.astype(str), autopct="%1.1f%%",
        colors=["gold", "lightskyblue", "lightcoral"])
plt.title("Store and Fwd Flag Share")
plt.tight_layout()
plt.show()

# =========================
# 8) HEATMAP (hour x weekday: avg duration)
# =========================
# pa seaborn: heatmap me imshow
pivot = (
    df_clean.dropna(subset=["weekday", "hour"])
    .pivot_table(index="weekday", columns="hour", values="trip_duration", aggfunc="mean")
)

# renditja e diteve
order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
pivot = pivot.reindex(order)

plt.figure()
plt.imshow(pivot.values, aspect="auto")
plt.title("Heatmap: Avg Trip Duration (weekday x hour)")
plt.xlabel("Hour of Day")
plt.ylabel("Weekday")
plt.xticks(range(0, 24), range(0, 24))
plt.yticks(range(len(pivot.index)), pivot.index)
plt.colorbar(label="Avg Duration (sec)")
plt.tight_layout()
plt.show()
