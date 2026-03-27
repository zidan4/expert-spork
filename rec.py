from sklearn.metrics import precision_score, recall_score

precision_score(y_train_5, y_train_pred) # == 3530 / (687 + 3530)
0.8370879772350012
recall_score(y_train_5, y_train_pred) # == 3530 / (1891 + 3530)
0.6511713705958311
