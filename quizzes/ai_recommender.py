def recommend_difficulty(score):
    if score < 50:
        return "We recommend Easy level quizzes for improvement."
    elif 50 <= score < 80:
        return "You are doing good! Try Medium level quizzes."
    else:
        return "Excellent! You can attempt Hard level quizzes."
