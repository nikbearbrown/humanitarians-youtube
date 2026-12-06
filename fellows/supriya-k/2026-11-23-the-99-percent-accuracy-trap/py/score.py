# The numbers for one set of yes/no
# predictions, from the four boxes
# of the confusion matrix.
from sklearn.metrics import (
    confusion_matrix)


def score(y, pred):
    tn, fp, fn, tp = confusion_matrix(
        y, pred).ravel()
    return {
        "accuracy": (tp + tn) / len(y),
        # of real fraud, share caught
        "recall": tp / (tp + fn),
        # of alarms, share real fraud;
        # no alarms: 0/0, undefined
        "precision": tp / (tp + fp)
        if tp + fp else None,
        "TN": tn, "FP": fp,
        "FN": fn, "TP": tp}


def show(name, s):
    pr = s["precision"]
    pr = (f"{pr:.1%}" if pr is not None
          else "undefined (no alarms)")
    print(f"{name}: accuracy "
          f"{s['accuracy']:.2%} | "
          f"recall {s['recall']:.1%} | "
          f"precision {pr}")
    print(f"  caught {s['TP']} of "
          f"{s['TP'] + s['FN']} fraud;"
          f" missed {s['FN']};"
          f" {s['FP']} false alarms;"
          f" {s['TN']} legit passed")
