from langchain_community.llms import Ollama

# Initialize the Mistral model running locally via Ollama
llm = Ollama(model="mistral")

import pandas as pd

# Load your dataset
df = pd.read_csv("sensex.csv")

# Extract only the structural information
schema_info = {
    "columns": df.columns.tolist(),
    "dtypes": df.dtypes.astype(str).to_dict(),
    "missing_values": df.isnull().sum().to_dict(),
    "shape": df.shape
}

print(schema_info)

prompt = f"""
You are a data scientist.

Here is dataset metadata:
{schema_info}

Write Python code using pandas, matplotlib, and seaborn to:
1. Generate summary statistics
2. Plot distributions for numerical columns
3. Plot correlation heatmap
4. Identify missing values visually

Only return executable Python code.
"""

# Generate the code
generated_code = llm.invoke(prompt)

print(generated_code)


# Generate a statistical summary of the dataset
analysis_summary = df.describe(include="all").to_string()

insight_prompt = f"""
You are a senior data scientist.

Here are summary statistics:
{analysis_summary}

Provide:
- Key patterns
- Potential data quality issues
- Interesting correlations
- Recommendations for modeling
"""

# Generate human-readable insights
insights = llm.invoke(insight_prompt)

print(insights)


