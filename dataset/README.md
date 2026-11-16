# Dataset

The models were trained on the **big_dataset** phishing URL corpus by Ebubekir Büber, from the original DEPHIDES work. It holds 5.2M URLs labelled as phishing or legitimate.

| Split | Phishing | Legitimate | Total |
|---|---:|---:|---:|
| train.txt | 1,624,623 | 2,017,363 | 3,641,986 |
| val.txt | 466,504 | 579,271 | 1,045,775 |
| test.txt | 229,766 | 285,314 | 515,080 |
| **Total** | 2,320,893 | 2,881,948 | 5,202,841 |

The files come to about 470 MB, which is too large for GitHub. Request access here: https://drive.google.com/drive/folders/13zj-HYEmYAyScb1nd4Lf329VJIHIUvhv?usp=drive_link

Put the three files in `dataset/big_dataset/` before training.
