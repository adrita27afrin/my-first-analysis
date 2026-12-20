# My first analysis

**Name:** Adrita Afrin

**Date:** 20th December, 2026

## What the script does

The script first loads 2 csv file containing the samples and counts. Then it creates a new variables: "control" and "treated" from the samples dataframe by using ".loc" to identify rows based on the condition(control/treated) and select the corresponding "sample" column. Then using the counts dataframe mean count value for both samples and treated were calculated. Then it created a new column and calculated the log2fold change for each gene by using the formula and running a loop function. Then finally the data was sorted and saved.

## What I found

* The gene with the largest increase in the treated samples is: MYC
* The gene with the largest decrease is: CDKN2A

## How to run it

To run it in Git

1. Clone the repository:

git clone https://github.com/adrita27afrin/lsma-practice.git

cd lsma-practice

2\. Install required python packages if not available alreadt (For example I used python version 3.9)

py -3.9 -m pip install pandas

3\. Finally:

py -3.9 python/summary.py

To run it in VSCode:

1. Copy the repository URL
2. Open VSCode.
3. Press: Ctrl+Shift+P. Search for Git:Clone.
4. Paste the repository URL.
5. After the repository opens go to terminal and check if pandas is available: python -c "import pandas; print(pandas.\_\_version\_\_)"
6. If pandas is not available: py -3.9 -m pip install pandas
7. If pandas is available or downloaded run the analysis: python python/summary.py

## What I learned about GitHub

I learned how to make a repository, what to exactly choose and why, what are the purpose for each folders. I learned how to use git bash terminal and git in VSCode along side how to write, change and save codes and files. Then finally learned how to run the codes.

