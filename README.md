# Predicting Multimorbidity Progression

## Project Overview
This study investigates the progression from a single
chronic disease to multimorbidity using statistical
and machine learning models on longitudinal RAND
HRS data.

**Author:** Khadija Al Harthi

**Supervisor:** Dr. Hamza Zidoum

**Course:** COMP6601

**Target Journal:** BMC Medical Informatics and
Decision Making

## Research Questions
1. How accurately can machine learning models predict
   multimorbidity progression within four years?
2. Which baseline factors are associated with
   multimorbidity progression?

## Dataset
- Source: RAND HRS Longitudinal File 2022 (V1)
- Baseline year: 2012
- Prediction horizon: 2016
- Descriptive follow-up: 2014–2020
- Baseline cohort: 4,653 participants
- Labeled participants: 3,964
- Progressed: 1,482
- Not progressed: 2,482
- Unknown outcomes: 689

## Methodology
- Data preparation and cohort selection
- Descriptive and attrition analysis
- Multivariable logistic regression
- Exploratory survey-weighted analysis
- Sensitivity analysis
- Stratified 70/15/15 data splitting
- Five-fold cross-validation
- Model evaluation and feature importance

## Machine Learning Models
- Dummy Classifier (baseline)
- Logistic Regression
- Random Forest
- XGBoost

## Repository Structure
- `Notebooks/`: Python analysis notebooks
- `Results/`: Aggregated research results
- `Figures/`: Research visualizations

## Execution Order
1. Data_Preparation.ipynb
2. Statistical_Analysis.ipynb
3. Machine_Learning.ipynb

## Data Availability and Privacy
The original RAND HRS dataset and individual-level
analytical data are not distributed in this repository.

Authorized users can obtain the dataset from:
https://hrsdata.isr.umich.edu/

Place the Stata dataset in a local `data/` directory
and execute the notebooks from the `Notebooks/`
directory. On case-sensitive systems, ensure folder
names match the paths defined in the notebooks.

## Project Status
Research analysis completed.
Research poster and manuscript in preparation.

This repository is developed for academic research.
The prediction models are exploratory and are not
intended for clinical decision-making.
