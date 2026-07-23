import Levenshtein

def calculate_cer(ground_truth, prediction):

    ground_truth = ground_truth.replace(" ", "").upper()
    prediction = prediction.replace(" ", "").upper()

    if len(ground_truth) == 0:
        return 0

    distance = Levenshtein.distance(ground_truth, prediction)

    return round(distance / len(ground_truth), 4)