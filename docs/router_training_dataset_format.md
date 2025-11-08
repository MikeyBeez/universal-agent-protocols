# Router Training Dataset Format
## Mapping Prompts to Protocols for Agent Orchestration

---

## Purpose
Train a router model to predict which protocols an agent needs to execute for any given prompt.

**Input**: User prompt (natural language)
**Output**: List of protocols with parameters (execution plan)

---

## Dataset Format (JSON)

```json
{
  "prompt": "string - the user's request",
  "protocols": [
    {
      "protocol": "protocol_name",
      "sequence": "number - execution order",
      "parameters": {
        "param1": "value1",
        "param2": "value2"
      },
      "conditional": "boolean - is this conditional on another protocol's output?",
      "depends_on": ["protocol_names - dependencies"]
    }
  ],
  "reasoning": "string - why these protocols (for training/debugging)",
  "difficulty": "easy|medium|hard",
  "source": "benchmark_name"
}
```

---

## Training Examples (100 samples to start)

### Example 1: Simple Information Retrieval
```json
{
  "prompt": "What's the current weather in Tokyo?",
  "protocols": [
    {
      "protocol": "web_search",
      "sequence": 1,
      "parameters": {
        "query": "Tokyo weather current",
        "timeout": 10
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "inform",
      "sequence": 2,
      "parameters": {
        "recipient": "user",
        "content": "{web_search.result}"
      },
      "conditional": false,
      "depends_on": ["web_search"]
    }
  ],
  "reasoning": "Simple factual query requiring real-time web data, then inform user",
  "difficulty": "easy",
  "source": "synthetic"
}
```

### Example 2: Multi-Step Research
```json
{
  "prompt": "Compare the GDP of Japan and Germany over the last decade and create a report",
  "protocols": [
    {
      "protocol": "request",
      "sequence": 1,
      "parameters": {
        "agent": "research_agent",
        "task": "fetch Japan GDP data 2015-2025"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "web_search",
      "sequence": 1,
      "parameters": {
        "query": "Japan GDP 2015-2025 historical data"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "web_search",
      "sequence": 2,
      "parameters": {
        "query": "Germany GDP 2015-2025 historical data"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "request",
      "sequence": 3,
      "parameters": {
        "agent": "analysis_agent",
        "task": "compare datasets and generate insights"
      },
      "conditional": false,
      "depends_on": ["web_search"]
    },
    {
      "protocol": "file_create",
      "sequence": 4,
      "parameters": {
        "type": "docx",
        "content": "{analysis_agent.output}",
        "filename": "gdp_comparison_report.docx"
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "inform",
      "sequence": 5,
      "parameters": {
        "recipient": "user",
        "content": "Report created",
        "attachment": "{file_create.url}"
      },
      "conditional": false,
      "depends_on": ["file_create"]
    }
  ],
  "reasoning": "Multi-step: research (parallel searches) → analysis → document creation → delivery",
  "difficulty": "medium",
  "source": "synthetic"
}
```

### Example 3: Code Execution with Retry
```json
{
  "prompt": "Write a Python script to analyze this CSV file and fix any errors",
  "protocols": [
    {
      "protocol": "file_read",
      "sequence": 1,
      "parameters": {
        "path": "{user_uploaded_file}",
        "format": "csv"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "request",
      "sequence": 2,
      "parameters": {
        "agent": "code_agent",
        "task": "generate Python script for CSV analysis"
      },
      "conditional": false,
      "depends_on": ["file_read"]
    },
    {
      "protocol": "code_execute",
      "sequence": 3,
      "parameters": {
        "code": "{code_agent.output}",
        "language": "python",
        "timeout": 30
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "error",
      "sequence": 4,
      "parameters": {
        "recipient": "code_agent",
        "error_details": "{code_execute.stderr}"
      },
      "conditional": true,
      "depends_on": ["code_execute"],
      "condition": "code_execute.exit_code != 0"
    },
    {
      "protocol": "retry_policy",
      "sequence": 5,
      "parameters": {
        "original_task": "code_execute",
        "max_retries": 3,
        "backoff": "exponential"
      },
      "conditional": true,
      "depends_on": ["error"],
      "condition": "error occurred"
    },
    {
      "protocol": "inform",
      "sequence": 6,
      "parameters": {
        "recipient": "user",
        "content": "Analysis complete",
        "results": "{code_execute.stdout}"
      },
      "conditional": false,
      "depends_on": ["code_execute"]
    }
  ],
  "reasoning": "File read → code generation → execution → conditional error handling with retry → inform user",
  "difficulty": "hard",
  "source": "synthetic"
}
```

### Example 4: E-commerce Task (from WebShop)
```json
{
  "prompt": "Find a budget-friendly red laptop with at least 16GB RAM under $800",
  "protocols": [
    {
      "protocol": "query_ref",
      "sequence": 1,
      "parameters": {
        "database": "product_db",
        "query": "laptops WHERE color=red AND ram>=16GB AND price<800",
        "sort_by": "price_asc"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "inform",
      "sequence": 2,
      "parameters": {
        "recipient": "user",
        "content": "Found {query_ref.count} matching laptops",
        "data": "{query_ref.results}"
      },
      "conditional": false,
      "depends_on": ["query_ref"]
    },
    {
      "protocol": "propose",
      "sequence": 3,
      "parameters": {
        "recipient": "user",
        "options": "{query_ref.results.top_3}",
        "prompt": "Which laptop would you like to purchase?"
      },
      "conditional": false,
      "depends_on": ["query_ref"]
    },
    {
      "protocol": "accept_proposal",
      "sequence": 4,
      "parameters": {
        "selected_option": "{user.choice}"
      },
      "conditional": true,
      "depends_on": ["propose"],
      "condition": "user responds"
    }
  ],
  "reasoning": "Database query with constraints → present results → negotiation (propose/accept)",
  "difficulty": "medium",
  "source": "webshop"
}
```

### Example 5: Real-time Monitoring (Financial)
```json
{
  "prompt": "Monitor Tesla stock and alert me if it drops below $180",
  "protocols": [
    {
      "protocol": "subscribe",
      "sequence": 1,
      "parameters": {
        "service": "market_data_api",
        "symbol": "TSLA",
        "event_type": "price_update",
        "frequency": "realtime"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "tell",
      "sequence": 2,
      "parameters": {
        "recipient": "monitoring_agent",
        "content": "{market_data_api.price_update}",
        "stream": true
      },
      "conditional": false,
      "depends_on": ["subscribe"]
    },
    {
      "protocol": "request_when",
      "sequence": 3,
      "parameters": {
        "agent": "alert_agent",
        "task": "send_notification",
        "condition": "price < 180",
        "priority": "high"
      },
      "conditional": true,
      "depends_on": ["tell"],
      "condition": "price threshold breached"
    },
    {
      "protocol": "confirm",
      "sequence": 4,
      "parameters": {
        "recipient": "user",
        "content": "Alert: TSLA dropped below $180. Current: ${tell.latest_price}",
        "method": "push_notification"
      },
      "conditional": true,
      "depends_on": ["request_when"],
      "condition": "alert triggered"
    }
  ],
  "reasoning": "Subscribe to real-time data → stream updates → conditional alert on threshold → notify user",
  "difficulty": "medium",
  "source": "synthetic"
}
```

### Example 6: From GAIA Benchmark (Real Example)
```json
{
  "prompt": "Which of the fruits shown in the 2008 painting 'Embroidery from Uzbekistan' were served as part of the October 1949 breakfast menu for the ocean liner that was later used as a floating prop for the film 'The Last Voyage'? Give the items as a comma-separated list, ordering them in clockwise order based on their arrangement in the painting starting from the 12 o'clock position.",
  "protocols": [
    {
      "protocol": "web_search",
      "sequence": 1,
      "parameters": {
        "query": "Embroidery from Uzbekistan 2008 painting"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "web_fetch",
      "sequence": 2,
      "parameters": {
        "url": "{web_search.best_result_url}",
        "extract": "image"
      },
      "conditional": false,
      "depends_on": ["web_search"]
    },
    {
      "protocol": "tool_invoke",
      "sequence": 3,
      "parameters": {
        "tool": "image_recognition",
        "input": "{web_fetch.image}",
        "task": "identify fruits clockwise from 12 o'clock"
      },
      "conditional": false,
      "depends_on": ["web_fetch"]
    },
    {
      "protocol": "web_search",
      "sequence": 4,
      "parameters": {
        "query": "The Last Voyage film ocean liner prop ship name"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "web_search",
      "sequence": 5,
      "parameters": {
        "query": "{web_search[4].ship_name} October 1949 breakfast menu"
      },
      "conditional": false,
      "depends_on": ["web_search"]
    },
    {
      "protocol": "web_fetch",
      "sequence": 6,
      "parameters": {
        "url": "{web_search[5].best_result_url}",
        "extract": "text"
      },
      "conditional": false,
      "depends_on": ["web_search"]
    },
    {
      "protocol": "request",
      "sequence": 7,
      "parameters": {
        "agent": "analysis_agent",
        "task": "intersect fruit lists: painting_fruits AND menu_fruits, ordered clockwise"
      },
      "conditional": false,
      "depends_on": ["tool_invoke", "web_fetch"]
    },
    {
      "protocol": "inform",
      "sequence": 8,
      "parameters": {
        "recipient": "user",
        "content": "{analysis_agent.result}",
        "format": "comma_separated_list"
      },
      "conditional": false,
      "depends_on": ["request"]
    }
  ],
  "reasoning": "Complex multi-step: image retrieval → image recognition → parallel web research → menu retrieval → list intersection → formatted response",
  "difficulty": "hard",
  "source": "gaia"
}
```

### Example 7: Software Engineering (from SWE-bench)
```json
{
  "prompt": "Fix the bug in Django where PostgreSQL connection parameters are not properly escaped",
  "protocols": [
    {
      "protocol": "file_read",
      "sequence": 1,
      "parameters": {
        "path": "django/db/backends/postgresql/",
        "recursive": true,
        "pattern": "*.py"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "web_search",
      "sequence": 2,
      "parameters": {
        "query": "Django PostgreSQL connection parameter escaping bug"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "request",
      "sequence": 3,
      "parameters": {
        "agent": "code_agent",
        "task": "analyze bug and generate fix",
        "context": ["{file_read.contents}", "{web_search.results}"]
      },
      "conditional": false,
      "depends_on": ["file_read", "web_search"]
    },
    {
      "protocol": "code_execute",
      "sequence": 4,
      "parameters": {
        "code": "{code_agent.patch}",
        "language": "python",
        "environment": "django_test"
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "code_execute",
      "sequence": 5,
      "parameters": {
        "code": "pytest tests/",
        "language": "bash",
        "environment": "django_test"
      },
      "conditional": false,
      "depends_on": ["code_execute"]
    },
    {
      "protocol": "retry_policy",
      "sequence": 6,
      "parameters": {
        "original_task": "request",
        "max_retries": 3,
        "error_context": "{code_execute[5].stderr}"
      },
      "conditional": true,
      "depends_on": ["code_execute"],
      "condition": "tests failed"
    },
    {
      "protocol": "file_create",
      "sequence": 7,
      "parameters": {
        "path": "fix.patch",
        "content": "{code_agent.final_patch}",
        "format": "git_diff"
      },
      "conditional": false,
      "depends_on": ["code_execute"]
    },
    {
      "protocol": "inform",
      "sequence": 8,
      "parameters": {
        "recipient": "user",
        "content": "Bug fixed",
        "attachment": "{file_create.path}",
        "test_results": "{code_execute[5].stdout}"
      },
      "conditional": false,
      "depends_on": ["file_create"]
    }
  ],
  "reasoning": "Code navigation → research → patch generation → testing → conditional retry → patch file creation → delivery",
  "difficulty": "hard",
  "source": "swe_bench"
}
```

### Example 8: Multi-Agent Coordination
```json
{
  "prompt": "Create a marketing campaign for our new product including blog post, social media, and email",
  "protocols": [
    {
      "protocol": "request",
      "sequence": 1,
      "parameters": {
        "agent": "research_agent",
        "task": "research product features and target audience"
      },
      "conditional": false,
      "depends_on": []
    },
    {
      "protocol": "request",
      "sequence": 2,
      "parameters": {
        "agent": "blog_agent",
        "task": "write blog post",
        "context": "{research_agent.output}"
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "request",
      "sequence": 3,
      "parameters": {
        "agent": "social_agent",
        "task": "create social media posts",
        "context": "{research_agent.output}"
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "request",
      "sequence": 4,
      "parameters": {
        "agent": "email_agent",
        "task": "write email campaign",
        "context": "{research_agent.output}"
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "broker",
      "sequence": 5,
      "parameters": {
        "task": "coordinate review",
        "agents": ["blog_agent", "social_agent", "email_agent"]
      },
      "conditional": false,
      "depends_on": ["request"]
    },
    {
      "protocol": "file_create",
      "sequence": 6,
      "parameters": {
        "type": "docx",
        "content": {
          "blog": "{blog_agent.output}",
          "social": "{social_agent.output}",
          "email": "{email_agent.output}"
        },
        "filename": "marketing_campaign.docx"
      },
      "conditional": false,
      "depends_on": ["broker"]
    },
    {
      "protocol": "inform",
      "sequence": 7,
      "parameters": {
        "recipient": "user",
        "content": "Campaign ready",
        "attachment": "{file_create.url}"
      },
      "conditional": false,
      "depends_on": ["file_create"]
    }
  ],
  "reasoning": "Research → parallel content creation by specialized agents → coordination → consolidation → delivery",
  "difficulty": "medium",
  "source": "synthetic"
}
```

---

## Dataset Statistics (Target)

### Size Goals:
- **Training Set**: 50,000 examples
  - From GAIA: 400 examples
  - From AgentBench: 10,000 examples
  - From SWE-bench: 20,000 examples
  - From WebShop: 10,000 examples
  - From Synthetic: 10,000 examples

- **Validation Set**: 5,000 examples
- **Test Set**: 5,000 examples

### Difficulty Distribution:
- Easy: 30% (1-2 protocols, straightforward)
- Medium: 50% (3-5 protocols, some conditionals)
- Hard: 20% (5+ protocols, complex dependencies)

### Protocol Coverage:
Ensure every protocol appears in at least 100 examples:
- **Core (KQML/FIPA-ACL)**: request, inform, query_ref, subscribe, tell, propose, accept_proposal, achieve, broker, error
- **Modern additions**: web_search, web_fetch, tool_invoke, code_execute, file_operations, retry_policy, api_auth, human_in_loop

---

## Router Model Training

### Architecture:
```
Input: Prompt (text)
  ↓
Encoder: BERT/T5/Claude
  ↓
Protocol Classifier: Multi-label classification
  ↓
Sequence Predictor: Order and dependencies
  ↓
Parameter Generator: Fill in protocol parameters
  ↓
Output: Execution plan (JSON)
```

### Loss Functions:
1. **Protocol Selection Loss**: Binary cross-entropy (multi-label)
2. **Sequence Loss**: Ordinal regression
3. **Parameter Loss**: Structured prediction
4. **Dependency Loss**: Graph matching

### Evaluation Metrics:
1. **Protocol Accuracy**: % of correct protocols selected
2. **Sequence Accuracy**: % of correct execution order
3. **Parameter Accuracy**: % of correct parameter values
4. **End-to-End Accuracy**: % of completely correct plans
5. **Execution Success Rate**: % that actually solve the task

---

## Data Generation Pipeline

### 1. Manual Annotation (Gold Standard)
- Take 1,000 prompts from benchmarks
- Expert annotators map to protocols
- Creates high-quality training seed

### 2. LLM-Assisted Generation
```python
# Use GPT-4/Claude to generate protocol mappings
prompt = """
Given this user prompt:
{user_prompt}

Available protocols:
{protocol_list}

Generate a JSON mapping showing:
1. Which protocols are needed
2. In what sequence
3. With what parameters
4. Any conditional logic

Output format: {example_json}
"""

# Generate 50k examples
# Human review 10% for quality
```

### 3. Trajectory Mining
- Many benchmarks include agent execution traces
- Parse actual trajectories to extract protocol sequences
- Validates what really works vs. theory

### 4. Synthetic Augmentation
- Template-based generation
- Varies parameters, complexity
- Ensures coverage of rare protocols

---

## Next Steps

1. **Start small**: Manually annotate 100 GAIA examples
2. **Build baseline router**: Simple classifier
3. **Test on real tasks**: Does it work?
4. **Scale up**: Use LLM to generate 50k examples
5. **Train production router**: Full model
6. **Iterate**: Improve based on failures

---

## Key Insight

**This training data solves the "agent interoperability" problem.**

A well-trained router can:
- Take any prompt
- Predict required protocols
- Generate execution plan
- Work with ANY agent framework that implements those protocols

**The router becomes the universal agent orchestrator.**
