def suggest_reuse(df):
    suggestions = []

    machines = df["machine"].unique()

    for m1 in machines:
        for m2 in machines:
            if m1 != m2:
                heat1 = df[df["machine"] == m1]["heat"].mean()
                energy2 = df[df["machine"] == m2]["energy"].mean()

                if heat1 > 30 and energy2 > 100:
                    suggestions.append(
                        f"Redirect heat from {m1} → {m2}"
                    )

    return suggestions