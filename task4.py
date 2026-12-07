import pandas as pd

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

def part_b(subjects:pd.DataFrame):
    """
    Answers the 4 queries defined in the assignment:
    1) Which hospital processes subjects most efficiently? Support your answer by printing the average appointment duration by hospital.

    2) Are there any subjects that are missing appointment data? 

    3) Which doctor spent the most time in appointments? Which doctor spent the least?


    4) Suppose the hospitals want to know if there is any correlation between age and appointment length, or gender and appointment length, so they can make better scheduling forecasts. Measure and print these correlations.
    """






# WRITTEN RESPONSE
# write your comments on the plot here