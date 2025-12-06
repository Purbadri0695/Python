import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import MultiLabelBinarizer
from sklearn.ensemble import RandomForestClassifier

st.set_page_config(page_title="AI-Powered Learning Pathway", layout="wide")
st.title("AI-Powered Personalized Learning Path Prototype with ML & Analytics")

# Load datasets
jobs_df = pd.read_csv("jobs.csv")
courses_df = pd.read_csv("courses.csv")
learner_data = pd.read_csv("learner_data.csv")

# -----------------------------
# User inputs
# -----------------------------
name = st.text_input("Name")
education = st.selectbox("Education level", ["10th", "12th", "Graduate"])
skills = st.text_area("Skills (comma separated)")
learning_pace = st.selectbox("Learning pace", ["slow", "medium", "fast"])
econ_status = st.selectbox("Economic Status", ["Low", "Medium", "High"])
aspiration_input = st.text_input("Career Goal (optional)")

# -----------------------------
# ML Model Preparation
# -----------------------------
def prepare_ml_data(df):
    df_copy = df.copy()
    df_copy['skills_list'] = df_copy['skills'].apply(lambda x: x.split())
    mlb = MultiLabelBinarizer()
    skills_encoded = mlb.fit_transform(df_copy['skills_list'])
    X = pd.DataFrame(skills_encoded, columns=mlb.classes_)
    X['education'] = df_copy['education'].map({'10th':0,'12th':1,'Graduate':2})
    X['learning_pace'] = df_copy['learning_pace'].map({'slow':0,'medium':1,'fast':2})
    y = df_copy['aspiration']
    return X, y, mlb

X, y, mlb = prepare_ml_data(learner_data)
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X, y)

# -----------------------------
# Recommendation Function
# -----------------------------
def recommend_pathway_ranked(user_skills, user_edu, user_pace, econ_status, aspiration=None):
    user_skills_list = [s.strip() for s in user_skills.split(",")]
    input_skills = [1 if skill in user_skills_list else 0 for skill in mlb.classes_]
    input_edu = {'education': {'10th':0,'12th':1,'Graduate':2}[user_edu]}
    input_pace = {'learning_pace': {'slow':0,'medium':1,'fast':2}[user_pace]}
    input_df = pd.DataFrame([input_skills + [input_edu['education'], input_pace]], columns=list(mlb.classes_) + ['education','learning_pace'])
    
    pred_job = clf.predict(input_df)[0] if not aspiration else aspiration
    job_row = jobs_df[jobs_df['job'].str.lower() == pred_job.lower()]
    
    if job_row.empty:
        return [], [], pd.DataFrame(), pred_job
    
    required_skills = [s.strip() for s in ",".join(job_row['skills'].values).split(",")]
    missing_skills = [s for s in required_skills if s not in user_skills_list]
    
    # Filter courses by missing skills and economic status
    recommended_courses = courses_df[
        (courses_df['skills'].apply(lambda x: any(ms in x for ms in missing_skills))) &
        (courses_df['cost_level'].str.lower() == econ_status.lower())
    ].copy()
    
    # Assign importance score: number of missing skills covered * NSQF level
    def course_score(row):
        course_skills = [s.strip() for s in row['skills'].split(",")]
        coverage = sum(1 for skill in missing_skills if skill in course_skills)
        return coverage * row['nsqf_level']
    
    recommended_courses['score'] = recommended_courses.apply(course_score, axis=1)
    recommended_courses = recommended_courses.sort_values(by='score', ascending=False)
    
    return required_skills, missing_skills, recommended_courses, pred_job

# -----------------------------
# Generate pathway
# -----------------------------
if st.button("Generate My ML + Analytics Pathway"):
    if not skills:
        st.warning("Enter your skills.")
    else:
        req, missing, rec_courses, pred_job = recommend_pathway_ranked(
            skills, education, learning_pace, econ_status, aspiration_input
        )
        
        st.subheader(f"Predicted / Target Career: {pred_job}")
        st.subheader("Required Skills")
        st.write(req)
        st.subheader("Missing Skills")
        st.write(missing)
        
        # Display recommended courses
        st.subheader("Recommended Learning Pathway")
        if rec_courses.empty:
            st.info("No courses found for your profile and economic status.")
        else:
            for i, row in rec_courses.iterrows():
                st.markdown(f"**Step {i+1}: {row['course_name']}**")
                st.write(f"- Duration: {row['duration_weeks']} weeks | NSQF Level: {row['nsqf_level']}")
                st.write(f"- Project: {row['project']} | Cost Level: {row['cost_level']}")
                st.write(f"- Importance Score: {row['score']}")
        
        # -----------------------------
        # Pie chart of skills known vs missing
        # -----------------------------
        fig1, ax1 = plt.subplots()
        known_skills_count = len(req) - len(missing)
        missing_skills_count = len(missing)

        if known_skills_count + missing_skills_count > 0:
            ax1.pie(
                [known_skills_count, missing_skills_count],
                labels=['Known Skills', 'Missing Skills'],
                autopct='%1.1f%%',
                colors=['#4CAF50','#FF5722']
            )
            st.pyplot(fig1)
        else:
            st.info("No skills data available to display pie chart.")

        # -----------------------------
        # Bar chart: courses vs NSQF level
        # -----------------------------
        if not rec_courses.empty:
            st.subheader("Course Roadmap Visualization")
            fig2, ax2 = plt.subplots(figsize=(8,4))
            ax2.barh(rec_courses['course_name'], rec_courses['nsqf_level'], color='#2196F3')
            ax2.set_xlabel("NSQF Level")
            ax2.set_ylabel("Courses")
            st.pyplot(fig2)
        else:
            st.info("No courses available to display roadmap.")
