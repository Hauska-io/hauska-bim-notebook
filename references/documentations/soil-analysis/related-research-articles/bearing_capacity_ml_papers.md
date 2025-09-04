# Machine Learning for Soil Bearing Capacity and Stability: Key Research Papers

## Liu & Liang (2024) – _Integrated ML for Shallow Foundation Bearing Capacity_

**Citation:** Liu, Y., & Liang, Y. (2024). _Integrated machine learning for modeling bearing capacity of shallow foundations_. Scientific Reports, 14, 8319. **Open Access** (CC BY) [nature.com](https://www.nature.com/articles/s41598-024-58534-5).  

**Methods & Input:** This study develops two novel ANN-based predictive models for a footing on two-layer soil, using a Multi-Layer Perceptron (7–6–1) optimized by metaheuristic algorithms (Backtracking Search Algorithm and Equilibrium Optimizer). Seven input features (related to soil properties like strength, unit weight, modulus, etc., and footing conditions such as embedment) were used to predict a “stability value” indicating whether settlement stays below a 5 cm failure threshold.  

**Key Outcomes:** The hybrid models significantly improved prediction of soil-foundation stability. The ANN’s training RMSE dropped ~12–17% when using BSA and EO optimizers, and classification accuracy (AUROC) rose from ~93.7% to ~94.1–94.3%. The best model (EO-ANN) achieved ~97% AUROC on test data, outperforming a conventional backpropagation ANN (95.2% AUROC). An explicit formula was derived from the optimized ANN, enabling convenient use of the model’s bearing capacity predictions in practice.  

**Relevance to Hauska BIM:** This work provides a high-accuracy **factor of safety surrogate model** for shallow foundations. Its ANN+metaheuristic approach quickly classifies stable vs. failed footing conditions, which is ideal for integration into a digital twin or BIM tool for real-time geotechnical checks. The published formula from the ML model can be directly embedded into the Hauska BIM Cognitive Tool to infer soil bearing capacity or stability without running full FEM analyses, enhancing on-site decision support.

---

## Suppakul et al. (2025) – _Tree-Ensemble Models for Caisson Capacity in Layered Clay_

**Citation:** Suppakul, R., Sangjinda, K., Jitchaijaroen, W., Phuksuksakul, N., Keawsawasvong, S., & Nuaklong, P. (2025). _Bearing capacity prediction of open caissons in two-layered clays using five tree-based machine learning algorithms_. Intelligent Geoengineering, 2(2), 55–65. https://doi.org/10.1016/j.ige.2025.04.001. **Open Access** (CC BY-NC-ND).  

**Methods & Input:** This paper applies five ensemble decision-tree techniques – Random Forest, Gradient Boosting (GBM), Extreme Gradient Boosting (XGBoost), AdaBoost, and CatBoost – to predict the undrained bearing capacity factor (Nc) of large open caisson foundations in two-layer clay strata. The training data (1,188 cases) come from validated Finite Element Limit Analysis simulations in which key geometrical parameters (caisson diameter, embedment depth, top layer thickness) and soil properties (undrained shear strengths of upper and lower clay layers) were varied.  

**Key Outcomes:** All five ML models achieved excellent accuracy in predicting caisson capacity. Coefficient of determination R² exceeded 0.976 and RMSE was below 0.02 for Nc across the test set, indicating predictions within a few percent of true values. AdaBoost and CatBoost performed best, slightly outperforming RF, GBM, and XGBoost in generalization. These ensemble models proved **more reliable than classical empirical formulas** for layered soil, offering a fast, data-driven alternative that can reduce the need for time-consuming numerical analysis in early design.  

**Relevance to Hauska BIM:** The high accuracy and efficiency of these tree-based models make them **practically integrable into BIM/digital twin environments**. For example, the Hauska BIM tool could use a trained CatBoost/AdaBoost model as a real-time surrogate predictor of deep foundation capacity in heterogeneous soil, avoiding intensive computation. The study demonstrates how ML can **enhance foundation design reliability** by quickly evaluating different soil layer scenarios, aligning with Hauska’s goal of ML-driven bearing capacity estimation and probabilistic stability checks.

---

## Zeini et al. (2025) – _Ensemble Boosting for Shallow Foundation on Sand_

**Citation:** Zeini, H.A., Seno, M.E., Shehab, E.Q., Abood, E.A., Imran, H., Bernardo, L.F.A., & Ribeiro, T.P. (2025). _Predicting the bearing capacity of shallow foundations on granular soil using ensemble machine learning models_. Geotechnics, 5(3), 57. https://doi.org/10.3390/geotechnics5030057. **Open Access** (CC BY).  

**Methods & Input:** This work leverages four boosting-based ML algorithms – AdaBoost, Gradient Boosting Regression Trees (GBRT), XGBoost, and LightGBM – to predict the ultimate bearing capacity of shallow footings on granular (cohesionless) soil. A dataset compiled from prior experimental load tests was used. Key input features include footing width (B), embedment depth (D), soil internal friction angle (φ), and footing length-to-width ratio (L/B). Hyperparameter tuning via grid search with cross-validation was employed for each model.  

**Key Outcomes:** The ensemble models achieved good predictive performance, with R² values of ~0.82–0.85 on both training and testing sets. Among the four, the GBRT model was the most accurate (highest R² ≈ 0.85 and lowest error) in predicting the sandy soil bearing capacity. Feature importance analysis showed footing width is the dominant factor influencing bearing capacity, followed by footing depth and soil friction angle – aligning with classical Terzaghi theory that larger foundations and deeper embedment increase capacity. Notably, the authors deployed a **web application** implementing the best model, to enable engineers worldwide to compute shallow foundation capacity by inputting soil and footing parameters.  

**Relevance to Hauska BIM:** This study is directly applicable to enhancing Hauska BIM’s bearing capacity module. The boosting models provide a data-driven **surrogate for classical bearing capacity calculations**, which can be integrated into a BIM platform for instant results. The identification of foundation width as a crucial feature underscores the tool’s ability to infer soil capacity from design parameters, and the successful development of a web app exemplifies how such ML models can be wrapped into user-friendly digital tools.

---

## Onyelowe et al. (2025) – _Data-Driven Framework for Pile Capacity on Rock_

**Citation:** Onyelowe, K.C., Hanandeh, S., Kamchoom, V., **et al.** (2025). _Developing advanced data-driven framework to predict the bearing capacity of piles on rock_. Scientific Reports, 15, 11051. https://doi.org/10.1038/s41598-025-96186-1. **Open Access**.  

**Methods & Input:** Focusing on deep foundations, this paper integrates multiple ML algorithms to predict the axial capacity of piles socketed in rock. The dataset includes pile load tests and in-situ measurements such as rock type/strength, penetration resistance (SPT), and pile embedment depth. Models: K*, M5Rules, ElasticNet, Decision Trees, and XNV (multi-view kernel learning).  

**Key Outcomes:** The framework achieved **high accuracy and generalization**, with the best models (Decision Tree, XNV) reaching R² ~0.91–0.94 and errors ~7–9%. The most influential factors were penetration resistance, embedment depth, and rock geological conditions. Explainability via SHAP confirmed feature importance.  

**Relevance to Hauska BIM:** Demonstrates how **probabilistic classifiers/regressors for pile capacity** can be integrated into BIM digital twins, updating in real-time as site investigation data becomes available. Aligns with Hauska’s vision of data-driven, explainable ML for deep foundations.

---

## Yadav et al. (2025) – _Ensemble ML for Slope Stability (Classification & Regression)_

**Citation:** Yadav, D.K., Chattopadhyay, S., Tripathy, D.P., **et al.** (2025). _Enhanced slope stability prediction using ensemble machine learning techniques_. Scientific Reports, 15, 7302. https://doi.org/10.1038/s41598-025-90539-6. **Open Access**.  

**Methods & Input:** ML models evaluated slope stability as both classification (stable vs. failed) and regression (FS value). Inputs: φ, cohesion, unit weight, slope angle, slope height. Models used: ensemble bagging and boosting (decision trees, random forests).  

**Key Outcomes:** Ensemble classifier >90% accuracy; ensemble regressor R² ~0.93–0.95. Ensembles improved accuracy 6–10% over single models. Robust, generalizable, and computationally efficient.  

**Relevance to Hauska BIM:** Provides a **factor of safety surrogate** for slopes, ideal for BIM-based excavation and slope monitoring. Aligns with Hauska’s ML enhancements as a **probabilistic failure classifier** with real-time BIM visualization.
