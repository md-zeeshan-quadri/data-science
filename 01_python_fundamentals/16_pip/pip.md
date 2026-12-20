1. What is PIP?
PIP (Pip Installs Packages) is Python's package-management tool.

It allows you to install, upgrade, uninstall, and manage external Python libraries.

For example, Python doesn't include every library you might need.

If you want to work with:
- NumPy — numerical computing
- Pandas — data manipulation
- Matplotlib — data visualization
- Scikit-learn — machine learning
- Requests — HTTP requests
You can install them using PIP.

2. Check whether PIP is installed
Open your terminal and execute:
pip --version

Output:
pip 22.0.2 from /usr/lib/python3/dist-packages/pip (python 3.10)


Recommended alternative:
python -m pip --version

Output:
pip 22.0.2 from /usr/lib/python3/dist-packages/pip (python 3.10)

This displays the installed PIP version.


3. Essential PIP Commands
Learn these commands carefully.
Command	                        Purpose
pip install numpy	            Install a package
pip uninstall numpy	            Uninstall a package
pip list	                    Show installed packages
pip show numpy	                Package information
pip install --upgrade numpy	    Upgrade a package
pip freeze	                    List installed packages
pip check	                    Check dependency compatibility

Best practice: Prefer python -m pip over pip to ensure you're using PIP associated with the intended Python interpreter.


4. Installing Your First Package
Let's install NumPy.
python -m pip install numpy

check have we already installed or not ?
python3 -m pip show numpy
Output:
Version: 2.2.6


For pandas checking:
python3 -c "import pandas as pd; print(pd.__version)"
Output:
2.3.3


For matplotlib checking:
python3 -m pip show matplotlib
Output:
Version: 3.10.9


5. Understanding requirements.txt
This is extremely important for professional Python development.

Imagine you create a Data Science project using:
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
Instead of manually documenting every dependency, you can create a requirements.txt file.

Generate it using:
python -m pip freeze > requirements.txt


Example contents:
numpy==2.2.0
pandas==2.2.3
matplotlib==3.10.0
scikit-learn==1.6.0


The versions above are illustrative.

To install all dependencies from the file:
python -m pip install -r requirements.txt


This makes it easier to reproduce your project environment on another computer.



Isme kya karna hai

Is section mein aapko requirements.txt file generate karna aur uska purpose samajhna hai. Ye professional Data Science projects mein bahut important hai.

Chaliye step-by-step karte hain.

Step 1: requirements.txt generate karo
Aapke VS Code terminal mein ye command run karo:

python3 -m pip freeze > requirements.txt

Ye command kya karegi?

pip freeze → Aapke Python environment mein installed packages ki list nikalega.

> → Output ko file mein save karega.

requirements.txt → File ka naam hai.

Aapke project folder mein requirements.txt file automatically create/update ho jayegi.

Step 2: File open karke dekho
VS Code Explorer mein requirements.txt par click karo.

Aapko kuch is tarah ki entries dikhengi:

numpy==2.2.6
pandas==2.3.3
matplotlib==3.10.9
Aapke system mein versions alag ho sakte hain. Ye bilkul normal hai.

Step 3: Iska actual purpose samjho
Imagine karo:

Aaj aapne apna Data Science project complete kiya. Kal aap kisi doosre computer par wahi project run karna chahte ho.

Aapko manually saare packages install nahi karne padenge.

Bas ye command run karni hogi:

python3 -m pip install -r requirements.txt

Python automatically listed dependencies install kar dega.


6. Practical Exercise
Hands-on Assignment
Complete these tasks:
1. Check your PIP version.
2. Install NumPy.
3. Install Pandas.
4. Install Matplotlib.
5. Display all installed packages.
6. Display NumPy package information.
7. Create a requirements.txt file.
8. Write a Python program importing all three libraries.