[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/NSWtX1gE)

<<<<<<< HEAD
# Instructions
> If you get stuck see the jupyter notebook for the step by step on how we filtered and cleaned this data ! 
=======
# Handling the Prescription Dataset
## 1. Initial split and push
The original prescription dataset "arcos_all.zip" is to big too push to the github repo, so we split the file into smaller parts by the command line:
```
split -b 4G large_dataset.zip "large_dataset_part_"
```
This will create multiple files named large_dataset_part_aa large_dataset_part_ab, etc., each under the 4 GB limit. Then, add each part to Git LFS:
```
git lfs track "large_dataset_part_*"
git add .
git commit -m "Add split dataset files"
git push
```

## 2. First time process
If you do not have "reassembled_prescription_data.zip" on your local device:

Reassemble the split files into a ZIP archive "reassembled_prescription_data.zip". It will reassemble the 5 parts into one single ZIP file for our further cleaning and analyzing process. This reassembling process is done **locally**. So ensure you got at least 20GB available on your local disk.
However, in the push process, please ensure **THE REASSEMBLED FILE IS IGNORED** and commit only the Notebook (**without add and commit the "reassembled_prescription_data.zip"**), otherwise, the large dataset will be tried to push to the github repo again, and that will cause an error.
```
echo "reassembled_prescription_data.zip" >> .gitignore
git add your_notebook.ipynb
git commit -m "Add analysis notebook"
git push
```
Explanation of the commands above:
(1) Adds the Line to .gitignore:
It appends the file name reassembled_prescription_data.zip to your .gitignore file.
.gitignore is a special file that tells Git to ignore specific files or directories, preventing them from being tracked or committed to the repository.
(2) Prevents the ZIP File from Being Added to Git:
After adding the line, Git will no longer track changes to reassembled_prescription_data.zip, and it will not be included in future commits.

## 3. Everytime process
If you already have "reassembled_prescription_data.zip", "unfiltered_prescription_data_FL.csv", "unfiltered_prescription_data_WA.csv" on your local device:

Comment out the reassembling code to aviod reassembling again. As long as the split files remain unchanged and are part of the repository, the reassembled file will remain consistent.
Read directly form local csv files "unfiltered_prescription_data_FL.csv" and "unfiltered_prescription_data_WA.csv" to load the data.
>>>>>>> cbd3afb570a493e09198f4303b94729447876e07
