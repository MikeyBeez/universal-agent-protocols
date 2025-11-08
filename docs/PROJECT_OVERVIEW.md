# Universal Agent Protocols Router - Project Overview

## The Core Insight

**Protocols should be callable functions that get injected into the LLM's context window.**

This isn't about building a meta-framework. It's about:
1. Defining protocols as OpenAI/Anthropic function schemas
2. Router selects relevant ones based on user prompt
3. Inject into context as available functions
4. LLM calls them to accomplish tasks
5. Protocols can call other protocols
6. Results flow back to LLM

## What We've Built

### 1. **Bootloader System** (`bootloader.md`)
- 10,000-15,000 token context initialization
- Loads core protocols (inform, request, error, request_protocol, query_state)
- Router injection point for task-specific protocols (5-10 additional)
- Execution state tracking
- Protocol composition guidelines
- Total overhead: ~20k-27.5k tokens, leaving 172k-180k for work

### 2. **Router Training Dataset Format** (`router_training_dataset_format.md`)
- Maps user prompts → protocol execution plans
- JSON format with:
  - Protocol sequence
  - Parameters
  - Dependencies
  - Conditional logic
- 8 detailed examples from simple to complex
- Training dataset target: 50,000 examples
  - GAIA: 400
  - AgentBench: 10,000
  - SWE-bench: 20,000
  - WebShop: 10,000
  - Synthetic: 10,000

### 3. **Agent Benchmark Analysis** (`agent_benchmark_datasets.md`)
- Comprehensive survey of 10+ major benchmarks
- **60,000+ real-world agent tasks available**
- Key datasets:
  - GAIA: 466 multi-step reasoning tasks
  - AgentBench: 13k tasks across 8 environments
  - SWE-bench: 24k+ software engineering tasks
  - WebShop: 12k e-commerce tasks
  - τ-bench, VisualAgentBench, SafeAgentBench, etc.

### 4. **Universal Agent Protocols Paper** (`universal_agent_protocols_paper.md`)
- Research paper outline
- Complete protocol specifications
- Implementation guide
- Evaluation methodology

## Current MCP Integration

The `mcp-protocol-engine` tool already implements:
- Protocol registration and detection
- Trigger-based routing (phrase, event, state, error)
- Active protocol execution tracking
- Step-by-step execution with validation
- State persistence

**Existing protocols:**
- repo-update
- auto-continuation
- error-recovery
- find-location
- create-project
- todo-management
- memory-storage/recall/clarification
- context-memory

## The Path Forward

### Phase 1: Router Implementation (Current Focus)
1. **Architecture Design**
   ```
   Input: User prompt (text)
     ↓
   Encoder: BERT-base/T5 (110M params)
     ↓
   Protocol Classifier: Multi-label classification
     ↓
   Sequence Predictor: Order and dependencies
     ↓
   Parameter Generator: Fill protocol parameters
     ↓
   Output: Execution plan (JSON)
   ```

2. **Training Data Generation**
   - Start with 100 manually annotated GAIA examples
   - Use GPT-4/Claude to generate 50k examples
   - Validate with actual agent trajectories
   - Ensure protocol coverage (every protocol in 100+ examples)

3. **Model Training**
   - Train on 5070 Ti GPU (~8 hours for BERT-base)
   - Multi-task learning:
     - Protocol selection (binary cross-entropy)
     - Sequence ordering (ordinal regression)
     - Parameter generation (structured prediction)
     - Dependency prediction (graph matching)

### Phase 2: Integration
1. Replace current trigger detection with trained router
2. Implement protocol composition engine
3. Add dynamic protocol loading
4. Build execution monitoring and error recovery

### Phase 3: Validation
1. Evaluate on GAIA validation set
2. Measure:
   - Protocol accuracy (% correct protocols)
   - Sequence accuracy (% correct order)
   - End-to-end task success rate
3. Compare against human performance
4. Identify failure modes

### Phase 4: Publication
1. Write research paper
2. Release:
   - Router model weights
   - Training dataset
   - Protocol specifications
   - Reference implementation
3. Share with community for scaling

## Why This Matters

### The Agent Interoperability Problem
Current agent frameworks are incompatible silos. Each implements their own:
- Tool calling conventions
- State management
- Error handling
- Multi-agent coordination

### The Solution
**A universal protocol standard + trained router = agent interoperability**

Any agent framework that implements these protocols can:
- Use the same router
- Compose with other agents
- Share tool implementations
- Leverage the same training data

### The Research Contribution
1. **First comprehensive agent protocol taxonomy** (based on 60k real tasks)
2. **First trained router** for protocol selection and orchestration
3. **Open standard** that anyone can implement
4. **Proof that it works** on real benchmarks

## Technical Requirements

### Hardware (Available)
- **5070 Ti GPU**: Train router, run 13B LLMs locally
- **Mac Mini**: Development and testing
- **Total cost**: ~$60/month electricity

### Software Stack
- **Router training**: PyTorch, Transformers, Datasets
- **Protocol engine**: TypeScript/Node.js (already built)
- **Evaluation**: Python, benchmark integration scripts
- **Local LLM**: Ollama, SGLang, vLLM

### Data Sources (All Open)
- GAIA: HuggingFace
- AgentBench: GitHub
- SWE-bench: GitHub + HuggingFace
- WebShop: GitHub
- All freely available under permissive licenses

## Next Immediate Actions

1. **Set up training pipeline**
   ```bash
   cd /Users/bard/Code/mcp-protocol-engine
   mkdir -p training/{data,models,scripts}
   ```

2. **Download GAIA dataset**
   ```python
   from datasets import load_dataset
   gaia = load_dataset("gaia-benchmark/GAIA", "2023_all")
   ```

3. **Create annotation tool**
   - Simple UI to map prompts → protocols
   - Start with 100 examples manually
   - Build intuition for patterns

4. **Implement baseline router**
   - Simple keyword-based classifier
   - Test on GAIA validation set
   - Establish baseline performance

5. **Scale up**
   - Use GPT-4 to generate 50k examples
   - Train full model
   - Iterate based on errors

## Success Metrics

### Short-term (1-2 weeks)
- [ ] 100 manually annotated examples
- [ ] Baseline router implemented
- [ ] Baseline accuracy on GAIA: >30%

### Medium-term (1-2 months)
- [ ] 50k training examples generated
- [ ] Full router trained
- [ ] GAIA validation accuracy: >50%
- [ ] Integration with mcp-protocol-engine

### Long-term (3-6 months)
- [ ] Research paper written
- [ ] Model and dataset released
- [ ] GAIA accuracy: >70%
- [ ] Community adoption begins

## Open Questions

1. **Protocol granularity**: Should we have 47 protocols (KQML/FIPA-ACL) or consolidate?
2. **Parameter generation**: How to handle complex structured parameters?
3. **Conditional logic**: Best way to represent if/else in execution plans?
4. **Error recovery**: Should retry logic be a protocol or meta-protocol?
5. **Multi-agent coordination**: How to handle agent-to-agent communication?

## Resources

### Documentation
- `/docs/bootloader.md` - Context initialization system
- `/docs/router_training_dataset_format.md` - Dataset format specification
- `/docs/agent_benchmark_datasets.md` - Available benchmarks survey
- `/docs/universal_agent_protocols_paper.md` - Research paper outline

### Code
- `/src/protocol-engine.ts` - Core execution engine
- `/src/protocol-definitions.ts` - Current protocol definitions
- `/src/types.ts` - Type definitions

### Data
- TBD: Training data will go in `/training/data/`
- TBD: Model checkpoints in `/training/models/`

## Contact & Collaboration

This is open research. The goal is to:
1. **Solve a fundamental problem** (agent interoperability)
2. **Share openly** (paper + code + data)
3. **Enable the community** (anyone can build on this)

Not about:
- Building a commercial product
- Keeping secrets
- Maximizing profit

**The insight is correct. The data exists. The path is clear.**

Let's build it.

---

*Last updated: November 7, 2025*
*Project lead: Mikey (mbonsign@medium.com)*
*Repository: /Users/bard/Code/mcp-protocol-engine*
