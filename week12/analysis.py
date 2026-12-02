import pandas as pd


def 정제(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    print("시작:", len(df))

    df = df.dropna(subset=["점수"])
    print("빈 칸 제거:", len(df))

    df = df.drop_duplicates()
    print("중복 제거:", len(df))

    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거:", len(df))
    return df


def 반별평균(df: pd.DataFrame) -> pd.Series:
    return df.groupby("반")["점수"].mean().round(2)


if __name__ == "__main__":
    raw = pd.read_csv("week12/scores_2026.csv")
    clean = 정제(raw)

    print("\n[반 / 과목 고유값]")
    print("반:", sorted(clean["반"].unique()))
    print("과목:", sorted(clean["과목"].unique()))

    math_df = clean[clean["과목"] == "수학"]
    print("\n[필터링] 수학 행 수:", len(math_df))

    print("\n[반별 평균]")
    print(반별평균(clean))

    print("\n[과목 × 반 평균 및 인원수]")
    print(clean.groupby(["과목", "반"])["점수"].agg(["count", "mean"]).round(2))

    print("\n[반별 요약 통계]")
    print(clean.groupby("반")["점수"].agg(["count", "mean", "median", "max"]).round(2))

    print("\n[합계 및 개수 검증]")
    print("그룹 합계의 합:", clean.groupby("반")["점수"].sum().sum(), "/ 전체 합:", clean["점수"].sum())
    print("그룹 개수의 합:", clean.groupby("반")["점수"].count().sum(), "/ 전체 행 수:", len(clean))

    print("\n[mini.csv 정제 및 반별 평균]")
    mini_clean = 정제(pd.read_csv("week12/mini.csv"))
    print(반별평균(mini_clean))