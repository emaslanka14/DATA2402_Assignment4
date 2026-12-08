import pandas as pd


appointments = pd.read_csv("data/appointments.csv")
doctors = pd.read_csv("data/doctors.csv")
events = pd.read_csv("data/events.csv")

def format_id_list(ids) -> str:
    """
    Helper function to format a list of subject IDs into a human-readable string.
    For example:
    - If the list is empty, return "no subjects".
    - If the list has one ID, return that ID.
    - If the list has two IDs, return "ID1 and ID2".
    - If the list has more than two IDs, return "ID1, ID2, ..., and IDn".
    """
    idList = list(ids)
    if not idList:
        return "no subjects"
    if len(idList) == 1:
        return idList[0]
    if len(idList) == 2:
        return f"{idList[0]} and {idList[1]}"
    return f"{', '.join(idList[:-1])}, and {idList[-1]}"


def part_a(subjects:pd.DataFrame):
    """
    Checks for duplicates, reports on duplicates. 
    
    """
    #Checking for duplicates
    idCols = ["first_name", "last_name", "gender", "age"]
    trueDupCols = idCols + ["breaths_per_min"]

    duplicateMask = subjects.duplicated(subset=idCols, keep=False)
    duplicates = subjects[duplicateMask].sort_values(by=idCols)

    trueDupMask = duplicates.duplicated(subset=trueDupCols, keep=False)
    trueDups = duplicates[trueDupMask].sort_values(by=trueDupCols)

    print(format_id_list(duplicates["subject_id"]), "are duplicates based on first name, last name, gender, and age.")
    if not trueDups.empty:
        for _, group in trueDups.groupby(trueDupCols, sort=False):
            idsStr = format_id_list(group["subject_id"])
            rate = group["breaths_per_min"].iloc[0]
            print(f"{idsStr} are true duplicates based on a matching breathing rate: {rate:.2f} breaths per minute.")
    else:
        print("No true duplicates found with matching breathing rate.")

    cleanDf = subjects.drop_duplicates(subset=trueDupCols)
    return cleanDf

def part_b(subjects:pd.DataFrame, verbose: bool = True):
    """
    Answers the 4 queries defined in the assignment:
    1) Which hospital processes subjects most efficiently? Support your answer by printing the average appointment duration by hospital.

    2) Are there any subjects that are missing appointment data? 

    3) Which doctor spent the most time in appointments? Which doctor spent the least?


    4) Suppose the hospitals want to know if there is any correlation between age and appointment length, or gender and appointment length, so they can make better scheduling forecasts. Measure and print these correlations.
    """
    # Check if subjects has valid columns
    required = {"subject_id", "age", "gender"}
    missing_cols = required - set(subjects.columns)
    if missing_cols:
        raise ValueError(f"subjects is missing required columns: {sorted(missing_cols)}")
    
    results = {}

    timeCalc = events.copy()
    timeCalc["dt"] = pd.to_datetime(timeCalc["time"])

    #Count occurrences of each event per appointment
    counts = timeCalc.pivot_table(
        index="appointment_id",
        columns="event",
        values="dt",
        aggfunc="count",
        fill_value=0,
    )
    #print("Duplicate events:\n", counts[counts > 1].dropna(how="all"))

    pivot = timeCalc.pivot_table(
    index="appointment_id",
    columns="event",
    values="dt",
    aggfunc="min",  # Safe if each event occurs once per appointment
    )
    missingEither = pivot[pivot[["check-in", "check-out"]].isna().any(axis=1)]
    outOfOrder = pivot[pivot["check-out"] < pivot["check-in"]]

    #print("Incomplete appointments:\n", missingEither)
    #print("Out-of-order appointments:\n", outOfOrder)

    if not missingEither.empty or not outOfOrder.empty:
        print("Some appointments are incomplete or out of order. These will be excluded from duration calculations.")
        pivot = pivot.drop(missingEither.index.union(outOfOrder.index))

    durationMin = (pivot["check-out"] - pivot["check-in"]).dt.total_seconds() / 60.0 #Divide total seconds to get minutes for comparison
    pivot["duration_min"] = durationMin

    appointmentsWithDuration = appointments.merge(pivot[["duration_min"]], left_on="appointment_id", right_index=True, how="left")

    #print(timeCalc.head())
    #print(pivot.head())
    #print(appointmentsWithDuration.head())
    appDurDoctors = appointmentsWithDuration.merge(doctors, left_on="attending_doctor_id", right_on="id", how="left")
    #print(appDurDoctors.head())
    #1) Which hospital processes subjects most efficiently? Support your answer by printing the average appointment duration by hospital.
    results["q1"] = appDurDoctors.groupby("hospital")["duration_min"].mean().sort_values(ascending=True)
    
    if verbose:
        print("Question 1 Answer: Hospital efficiency (average appointment duration):")
        print(results["q1"])

    #2) Are there any subjects that are missing appointment data?
    subjectsIdSet = set(subjects["subject_id"])
    appointmentsIdSet = set(appointments["subject_id"])
    missingSubjects = subjectsIdSet - appointmentsIdSet
    results["q2"] = f"Subjects with missing appointment data: {', '.join(missingSubjects)}"

    if verbose and missingSubjects:
        print("Question 2 Answer: Subjects with missing appointment data:", missingSubjects)
    elif verbose:
        print("Question 2 Answer: No subjects are missing appointment data.")

    #3) Which doctor spent the most time in appointments? Which doctor spent the least?
    doctorDurations = appDurDoctors.groupby("name")["duration_min"].sum()
    results["q3"] = f"Doctor with most time in appointments: {doctorDurations.idxmax()} ({doctorDurations.max():.2f} minutes), Doctor with least time in appointments: {doctorDurations.idxmin()} ({doctorDurations.min():.2f} minutes)"
    if verbose:
        print("Question 3 Answer:", results["q3"])

    #4) Suppose the hospitals want to know if there is any correlation between age and appointment length, or gender and appointment length, so they can make better scheduling forecasts. Measure and print these correlations.
    clientAppointmentData = appointmentsWithDuration.merge(subjects, on="subject_id", how="left")
    
    ageLengthCorr = clientAppointmentData["age"].corr(clientAppointmentData["duration_min"])
    genderLengthCorr = clientAppointmentData["gender"].map({"Male": 0, "Female": 1}).corr(clientAppointmentData["duration_min"])
    results["q4"] = f"Correlation between age and appointment length: {ageLengthCorr:.4f}, Correlation between gender and appointment length: {genderLengthCorr:.4f}"
    
    if verbose:
        print("Question 4 Answer:", results["q4"])

    return results

