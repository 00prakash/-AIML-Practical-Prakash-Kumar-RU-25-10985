# Name: Prakash Kumar | Roll No: ERP:RU-25-10985
"""Tutorial 14: Accuracy, precision, recall and F1-score from a confusion matrix.

                     Predicted Positive   Predicted Negative
     Actual Positive        TP = 45             FN = 5
     Actual Negative        FP = 10             TN = 40

Run:  python T14_classification_metrics.py             (uses the matrix above)
      python T14_classification_metrics.py TP FP FN TN (your own numbers)
"""
import sys


def metrics(tp, fp, fn, tn):
    total = tp + fp + fn + tn
    accuracy = (tp + tn) / total
    precision = tp / (tp + fp)
    recall = tp / (tp + fn)
    f1 = 2 * precision * recall / (precision + recall)
    return total, accuracy, precision, recall, f1


def main():
    tp, fp, fn, tn = (45, 10, 5, 40) if len(sys.argv) != 5 else map(int, sys.argv[1:])
    total, acc, prec, rec, f1 = metrics(tp, fp, fn, tn)
    print(f"TP={tp}  FP={fp}  FN={fn}  TN={tn}   (total = {total})\n")
    print(f"Accuracy  = (TP+TN)/Total        = ({tp}+{tn})/{total}      = {acc:.4f}  ({acc * 100:.1f}%)")
    print(f"Precision = TP/(TP+FP)           = {tp}/({tp}+{fp})          = {prec:.4f}")
    print(f"Recall    = TP/(TP+FN)           = {tp}/({tp}+{fn})           = {rec:.4f}")
    print(f"F1-score  = 2PR/(P+R)            = 2x{prec:.4f}x{rec:.4f}/({prec:.4f}+{rec:.4f}) = {f1:.4f}")
    print(f"\nSpecificity = TN/(TN+FP) = {tn / (tn + fp):.4f}   |   False-positive rate = {fp / (fp + tn):.4f}")


if __name__ == "__main__":
    main()
