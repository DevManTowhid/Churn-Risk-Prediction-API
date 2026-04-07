import pandas as pd
import numpy as np
import os

def generate_data(num_users=10000):
    np.random.seed(42)
    
    # Simulate user features
    user_ids = range(1, num_users + 1)
    days_since_last_login = np.random.randint(0, 30, num_users)
    streak_count = np.random.randint(0, 100, num_users)
    lessons_completed_7d = np.random.randint(0, 50, num_users)
    is_premium = np.random.choice([0, 1], num_users, p=[0.8, 0.2])
    
    # Logic for churn: higher chance if they haven't logged in recently and have low streaks
    churn_prob = (days_since_last_login / 30.0) * 0.5 + (1 - streak_count / 100.0) * 0.3 - (is_premium * 0.1)
    churn_prob = np.clip(churn_prob, 0, 1)
    
    # 1 = Churned, 0 = Retained
    churned = np.random.binomial(1, churn_prob)
    
    df = pd.DataFrame({
        'user_id': user_ids,
        'days_since_last_login': days_since_last_login,
        'streak_count': streak_count,
        'lessons_completed_7d': lessons_completed_7d,
        'is_premium': is_premium,
        'churned': churned
    })
    
    # Save to a data directory
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/synthetic_crm_data.csv', index=False)
    print(f"Generated {num_users} user records and saved to data/synthetic_crm_data.csv")
    print(f"Overall Churn Rate: {df['churned'].mean():.2%}")

if __name__ == "__main__":
    generate_data()