import os
import pandas as pd

FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lab_schedule.csv")


def load_data() -> pd.DataFrame:
    return pd.read_csv(FILE)


def save_data(df: pd.DataFrame) -> None:
    df.to_csv(FILE, index=False)


def check_availability(lab: str, day: str, time: str) -> dict:
    df = load_data()
    match = df[(df["lab"] == lab) & (df["day"] == day) & (df["time"] == time)]

    if match.empty:
        return {"available": True, "message": f"{lab} is available on {day} at {time}."}

    row = match.iloc[0]
    if row["status"] == "Free":
        return {"available": True, "message": f"{lab} is available on {day} at {time}."}

    return {
        "available": False,
        "message": f"{lab} is occupied by {row['booked_by']} for {row['purpose']}.",
        "purpose": row["purpose"],
    }


def suggest_alternatives(day: str, time: str) -> list:
    df = load_data()
    free_labs = df[(df["day"] == day) & (df["time"] == time) & (df["status"] == "Free")]
    return free_labs[["lab", "floor", "day", "time"]].to_dict(orient="records")


def book_lab(lab: str, day: str, time: str, purpose: str, semester: str) -> bool:
    df = load_data()
    idx = df[(df["lab"] == lab) & (df["day"] == day) & (df["time"] == time)].index

    if len(idx) > 0 and df.loc[idx[0], "status"] == "Free":
        df.loc[idx[0], "status"] = "Booked"
        df.loc[idx[0], "purpose"] = purpose
        df.loc[idx[0], "booked_by"] = semester
        save_data(df)
        return True
    return False
