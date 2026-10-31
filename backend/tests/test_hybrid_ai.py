
from pathlib import Path

from cv_analyzer import analyze_cv
from hybrid_recommender import recommend_careers_hybrid


def test_backend_cv_recommends_backend_developer():
    cv_path = (
        Path(__file__).resolve().parent
        / "sample_backend_cv.txt"
    )

    text = cv_path.read_text(encoding="utf-8")
    analysis = analyze_cv(text)

    results = recommend_careers_hybrid(
        cv_text=text,
        student_skills=analysis["skills"],
        top_n=15
    )

    assert len(results) == 15
    assert results[0]["career"] == "Backend Developer"

    backend = results[0]

    assert backend["skill_match_percentage"] == 100.0
    assert backend["missing_skills"] == []


def test_data_analyst_cv_recommends_data_analyst():
    cv_path = (
        Path(__file__).resolve().parent
        / "sample_data_analyst_cv.txt"
    )

    text = cv_path.read_text(encoding="utf-8")
    analysis = analyze_cv(text)

    assert "Excel" in analysis["skills"]
    assert "Statistics" in analysis["skills"]

    results = recommend_careers_hybrid(
        cv_text=text,
        student_skills=analysis["skills"],
        top_n=5
    )

    assert len(results) == 5
    assert results[0]["career"] == "Data Analyst"
    assert results[0]["skill_match_percentage"] == 100.0


def test_electrical_engineer_cv_recommends_electrical_engineer():
    cv_path = (
        Path(__file__).resolve().parent
        / "sample_electrical_engineer_cv.txt"
    )

    text = cv_path.read_text(encoding="utf-8")
    analysis = analyze_cv(text)

    expected_skills = {
        "MATLAB",
        "Simulink",
        "Circuit Design",
        "Electronics",
        "PCB Design",
        "Arduino",
        "C",
        "PLC",
        "Electrical Systems",
        "Control Systems",
        "AutoCAD",
    }

    assert expected_skills.issubset(set(analysis["skills"]))

    results = recommend_careers_hybrid(
        cv_text=text,
        student_skills=analysis["skills"],
        top_n=5,
    )

    assert len(results) == 5
    assert results[0]["career"] == "Electrical Engineer"
    assert results[0]["skill_match_percentage"] == 80.0


from cv_analyzer import normalize_skills


def test_c_programming_normalization():
    skills = normalize_skills([
        "C Programming",
        "C Language",
        "C"
    ])

    assert skills == ["C"]




def test_embedded_systems_recognizes_c_skill():
    cv_path = (
        Path(__file__).resolve().parent
        / "sample_electrical_engineer_cv.txt"
    )

    text = cv_path.read_text(encoding="utf-8")
    analysis = analyze_cv(text)

    # C is detected as a technical skill
    assert "C" in analysis["skills"]

    # Embedded Systems is mentioned only as a career interest
    assert "Embedded Systems" not in analysis["skills"]
    assert "Embedded Systems" in analysis["career_interests"]

    results = recommend_careers_hybrid(
        cv_text=text,
        student_skills=analysis["skills"],
        top_n=15,
    )

    embedded = next(
        result for result in results
        if result["career"] == "Embedded Systems Engineer"
    )

    assert "C" in embedded["matching_skills"]
    assert "Embedded Systems" not in embedded["matching_skills"]
    assert embedded["skill_match_percentage"] == 20.0


def test_embedded_systems_skill_detection():
    text = (
        "Designed embedded systems using ARM "
        "microcontrollers and Arduino boards."
    )

    analysis = analyze_cv(text)
    detected_skills = set(analysis["skills"])

    assert "Arduino" in detected_skills
    assert "Microcontrollers" in detected_skills
    assert "Embedded Systems" in detected_skills



def test_career_interests_are_not_counted_as_skills():
    text = (
        "TECHNICAL SKILLS\n"
        "Python, SQL\n"
        "CAREER INTERESTS\n"
        "Embedded Systems, Control Systems"
    )

    analysis = analyze_cv(text)

    assert "Python" in analysis["skills"]
    assert "SQL" in analysis["skills"]

    assert "Embedded Systems" not in analysis["skills"]
    assert "Control Systems" not in analysis["skills"]

    assert "Embedded Systems" in analysis["career_interests"]
    assert "Control Systems" in analysis["career_interests"]


def test_alternative_cv_headings():
    text = (
        "Technical Skills:\n"
        "Python, SQL\n"
        "Career Goals:\n"
        "Machine Learning\n"
        "Professional Experience:\n"
        "Developed APIs using FastAPI"
    )

    analysis = analyze_cv(text)

    assert "Python" in analysis["skills"]
    assert "SQL" in analysis["skills"]
    assert "FastAPI" in analysis["skills"]

    assert "Machine Learning" not in analysis["skills"]
    assert analysis["career_interests"] == ["Machine Learning"]
