import numpy as np

scores = np.array([
    [45, 60, 75, 80],   # student 0
    [55, 48, 52, 58],   # student 1
    [90, 95, 88, 92],   # student 2
    [30, 35, 40, 45],   # student 3
    [70, 65, 60, 55],   # student 4
    [85, 80, 78, 82]    # student 5
])
print("\nDIMENSION AND SHAPE")
print(scores.ndim)
print(scores.shape)

#Rows are students and columns are subjects
print("\nSLICING")
print(scores[2])
print(scores[:,1])
print(scores[:,-1])

print("\nDATA CLEANING")
cleaned = np.where(scores < 50, 0, scores)

cleaned = np.where(cleaned > 90, 90, cleaned)
print(cleaned)

print("\nBONUS")
bonus = np.array([5,5,5,5]).reshape(1, -1 )
cleaned += bonus
print(cleaned) 

print("\nPenalty")
penalty = np.array([2,2,2,2,2,2]).reshape(-1,1)
cleaned -= penalty
print(cleaned)

print("\nSTATISTICS WITH AXIS ")
average_score = cleaned.mean(axis=1)
average_student = cleaned.mean(axis=0)
num_passed = np.sum(cleaned >= 50, axis=1)
print(average_score)
print(average_student)
print(num_passed)

print("\nBOOLEAN LOGIC")
passed_subj = np.all(cleaned >= 50,axis=1)
print(passed_subj)
one_subj = np.any(cleaned >= 50, axis=1)
print(one_subj)
failed = ~one_subj
print(failed)
print("\nACADEMIC STATUS LOGIC")
status = np.array([''] * len(cleaned))
status = np.where((average_score >= 75 )& (passed_subj), 'EXCELLENT',
                  np.where((average_score < 75) & (passed_subj) , 'Pass',np.where((one_subj) & ~(passed_subj), 'Credit', 'Fail')

))

print("\nSTRUCTURAL CHANGES")
new_cleaned = np.delete(cleaned,1,axis=0)
new_cleaned = np.delete(new_cleaned, -1, axis=1)

print(new_cleaned)

print("\nFINAL REPORT")
for i in range(len(new_cleaned)):
    print(f"Student: {i} | Avg:{average_score[i]:.2f} | Passed:{num_passed[i]} | Status:{status[i]}")

#axis = 0 because we are moving down students to delete
#axis = 1 because we  are moving across each row to delete a subject