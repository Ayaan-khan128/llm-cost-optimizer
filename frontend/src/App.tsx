
import { useState } from "react";
import {
  Sparkles,
  Plus,
  Trash2,
  BarChart3,
  Zap,
  BrainCircuit,
  ArrowRight,
} from "lucide-react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import "./App.css";

interface Workload {
  id: number;
  provider: string;
  model: string;
  input_tokens: number;
  output_tokens: number;
}

interface WorkloadResult {
  provider: string;
  model: string;
  original_cost: number;
  optimized_cost: number;
  cache_savings: number;
  batch_savings: number;
  meterline_savings: number;
  total_savings: number;
}

function App() {
  const [workloads, setWorkloads] = useState<Workload[]>([
    {
      id: 1,
      provider: "openai",
      model: "gpt-6.2-sol",
      input_tokens: 100000,
      output_tokens: 20000,
    },
  ]);

  const [results, setResults] = useState<any>(null);
  const [recommendations, setRecommendations] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [useBatch, setUseBatch] = useState(false);
  const [useMeterline, setUseMeterline] = useState(true);
  const [cachedInputTokens, setCachedInputTokens] = useState(0);
  const [cacheWriteTokens, setCacheWriteTokens] = useState(0);
  const [cacheWriteTtl, setCacheWriteTtl] = useState("5m");
  const chartData = results
  ? [
      {
        name: "Original cost",
        cost: results.summary.original_cost,
      },
      {
        name: "Optimized cost",
        cost: results.summary.optimized_cost,
      },
    ]
  : [];

  const addWorkload = () => {
    setWorkloads([
      ...workloads,
      {
        id: Date.now(),
        provider: "openai",
        model: "gpt-6.2-sol",
        input_tokens: 100000,
        output_tokens: 20000,
      },
    ]);
  };

  const removeWorkload = (id: number) => {
    setWorkloads(workloads.filter((item) => item.id !== id));
  };

  const updateWorkload = (
    id: number,
    field: keyof Workload,
    value: string | number
  ) => {
    setWorkloads(
      workloads.map((item) =>
        item.id === id ? { ...item, [field]: value } : item
      )
    );
  };

  const analyzeWorkloads = async () => {
    if (useBatch && (cachedInputTokens > 0 || cacheWriteTokens > 0)) {
  setError("Batch processing and prompt caching cannot be combined.");
  return;
}

if (cachedInputTokens + cacheWriteTokens > 0) {
  const invalidWorkload = workloads.some(
    (item) => cachedInputTokens + cacheWriteTokens > item.input_tokens
  );

  if (invalidWorkload) {
    setError("Cached and cache-write tokens cannot exceed input tokens.");
    return;
  }
}
    setLoading(true);
    setError("");
    setResults(null);

    try {
      const response = await fetch(
        "https://llm-cost-optimizer-k8hs.onrender.com/api/workloads/analyze-batch",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
         body: JSON.stringify({
  workloads: workloads.map(({ id, ...item }) => item),
  use_batch: useBatch,
  use_meterline: useMeterline,
  meterline_eligible: true,
  cached_input_tokens: cachedInputTokens,
  cache_write_tokens: cacheWriteTokens,
  cache_write_ttl: cacheWriteTtl,
}),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Analysis failed");
      }

      setResults(data);
      const recommendationResponse = await fetch(
  "https://llm-cost-optimizer-k8hs.onrender.com/api/workloads/recommendations",
  {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      provider: workloads[0].provider,
      model: workloads[0].model,
      input_tokens: workloads[0].input_tokens,
      output_tokens: workloads[0].output_tokens,
    }),
  }
);

const recommendationData = await recommendationResponse.json();

if (recommendationResponse.ok) {
  setRecommendations(recommendationData.recommendations);
} else {
  setRecommendations([]);
}
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "Something went wrong"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="navbar">
        <div className="brand">
          <div className="brand-icon">
            <BrainCircuit size={23} />
          </div>
          <span>Meterline</span>
        </div>
        <span className="nav-label">LLM COST OPTIMIZER</span>
      </header>

      <main className="main-content">
        <section className="hero">
          <div className="eyebrow">
            <Sparkles size={15} />
            INTELLIGENT AI COST MANAGEMENT
          </div>

          <h1>
            Optimize your LLM costs.
            <br />
            <span>Not your potential.</span>
          </h1>

          <p>
            Analyze your AI workloads, discover cheaper model alternatives,
            and understand how much your organization can save.
          </p>
        </section>

        <section className="workload-section">
          <div className="section-heading">
            <div>
              <h2>Your workloads</h2>
              <p>Add the models and token usage you want to analyze.</p>
            </div>

            <button className="add-button" onClick={addWorkload}>
              <Plus size={17} />
              Add workload
            </button>
          </div>

          {workloads.map((workload, index) => (
            <div className="workload-card" key={workload.id}>
              <div className="card-heading">
                <span>WORKLOAD {index + 1}</span>

                {workloads.length > 1 && (
                  <button
                    className="delete-button"
                    onClick={() => removeWorkload(workload.id)}
                  >
                    <Trash2 size={17} />
                  </button>
                )}
              </div>

              <div className="form-grid">
                <label>
                  Provider
                  <select
                    value={workload.provider}
                    onChange={(e) =>
                      updateWorkload(
                        workload.id,
                        "provider",
                        e.target.value
                      )
                    }
                  >
                    <option value="openai">OpenAI</option>
                    <option value="anthropic">Anthropic</option>
                    <option value="google">Google Gemini</option>
                    <option value="mistral">Mistral</option>
                    <option value="deepseek">DeepSeek</option>
                    <option value="together">Together AI</option>
                  </select>
                </label>

                <label>
                  Model
                  <input
                    value={workload.model}
                    onChange={(e) =>
                      updateWorkload(
                        workload.id,
                        "model",
                        e.target.value
                      )
                    }
                    placeholder="Enter exact model ID"
                  />
                </label>

                <label>
                  Monthly input tokens
                  <input
                    type="number"
                    min="0"
                    value={workload.input_tokens}
                    onChange={(e) =>
                      updateWorkload(
                        workload.id,
                        "input_tokens",
                        Number(e.target.value)
                      )
                    }
                  />
                </label>

                <label>
                  Monthly output tokens
                  <input
                    type="number"
                    min="0"
                    value={workload.output_tokens}
                    onChange={(e) =>
                      updateWorkload(
                        workload.id,
                        "output_tokens",
                        Number(e.target.value)
                      )
                    }
                  />
                </label>
              </div>
            </div>
          ))}
          <div className="optimization-options">
  <h3>Optimization strategies</h3>

  <label className="optimization-option">
    <input
      type="checkbox"
      checked={useBatch}
      onChange={(e) => setUseBatch(e.target.checked)}
    />
    <span>
      <strong>Batch processing</strong>
      <small>Apply supported provider batch discounts.</small>
    </span>
  </label>

  <label className="optimization-option">
    <input
      type="checkbox"
      checked={useMeterline}
      onChange={(e) => setUseMeterline(e.target.checked)}
    />
    <span>
      <strong>Meterline committed capacity</strong>
      <small>Apply the 20% discount when eligible.</small>
    </span>
  </label>
</div>
<div className="optimization-options">
  <h3>Prompt caching</h3>

  <label className="optimization-option">
    <span>
      <strong>Cached input tokens</strong>
      <small>Number of input tokens already stored in cache.</small>
      <input
        type="number"
        min="0"
        value={cachedInputTokens}
        onChange={(e) => setCachedInputTokens(Number(e.target.value))}
      />
    </span>
  </label>

  <label className="optimization-option">
    <span>
      <strong>Cache-write tokens</strong>
      <small>Number of input tokens to write into cache.</small>
      <input
        type="number"
        min="0"
        value={cacheWriteTokens}
        onChange={(e) => setCacheWriteTokens(Number(e.target.value))}
      />
    </span>
  </label>

  <label className="optimization-option">
    <span>
      <strong>Cache duration</strong>
      <select
        value={cacheWriteTtl}
        onChange={(e) => setCacheWriteTtl(e.target.value)}
      >
        <option value="5m">5 minutes</option>
        <option value="1h">1 hour</option>
      </select>
    </span>
  </label>
</div>

          {error && <div className="error-message">{error}</div>}

          <button
            className="analyze-button"
            onClick={analyzeWorkloads}
            disabled={loading || workloads.length === 0}
          >
            {loading ? "Analyzing workloads..." : "Analyze my AI costs"}
            {!loading && <ArrowRight size={18} />}
          </button>
        </section>

        {results && (
          <section className="results-section">
            <div className="results-heading">
              <BarChart3 size={22} />
              <h2>Optimization results</h2>
            </div>

            <div className="results-grid">
              <div className="result-card">
                <span>Original monthly cost</span>
                <strong>${results.summary.original_cost.toFixed(4)}</strong>
              </div>

              <div className="result-card">
                <span>Optimized monthly cost</span>
                <strong>${results.summary.optimized_cost.toFixed(4)}</strong>
              </div>

              <div className="result-card savings-card">
                <span>Potential monthly savings</span>
                <strong>${results.summary.total_savings.toFixed(4)}</strong>
              </div>
            </div>

            <p className="result-note">
              <Zap size={16} />
              Analyzed {results.workload_count} workload(s) successfully.
            </p>
            <div className="chart-container">
  <h3>Monthly cost comparison</h3>
  <ResponsiveContainer width="100%" height={280}>
    <BarChart data={chartData}>
      <CartesianGrid strokeDasharray="3 3" />
      <XAxis dataKey="name" />
      <YAxis />
      <Tooltip
        formatter={(value) => `$${Number(value).toFixed(4)}`}
      />
      <Bar dataKey="cost" fill="#635bff" radius={[6, 6, 0, 0]} />
    </BarChart>
  </ResponsiveContainer>
</div>
<div className="recommendations-container">
  <h3>Cheaper model alternatives</h3>
  <p>Explore lower-cost models from the same provider.</p>

  {recommendations.length > 0 ? (
    <div className="recommendations-list">
      {recommendations.map((item, index) => (
        <div className="recommendation-card" key={item.model}>
          <div>
            <strong>{item.model}</strong>
            <span>{item.tier.toUpperCase()} TIER</span>
          </div>
          <span className="recommendation-number">
            Alternative {index + 1}
          </span>
        </div>
      ))}
    </div>
  ) : (
    <p>No cheaper alternatives available.</p>
  )}
</div>
<div className="breakdown-container">
  <h3>Individual workload breakdown</h3>

  {results.results.map((item: WorkloadResult, index: number) => (
    <div className="breakdown-card" key={`${item.provider}-${item.model}-${index}`}>
      <div className="breakdown-heading">
        <strong>{item.model}</strong>
        <span>{item.provider.toUpperCase()}</span>
      </div>

      <div className="breakdown-values">
        <div>
          <span>Original cost</span>
          <strong>${item.original_cost.toFixed(4)}</strong>
        </div>
        <div>
          <span>Optimized cost</span>
          <strong>${item.optimized_cost.toFixed(4)}</strong>
        </div>
        <div>
          <span>Total savings</span>
          <strong>${item.total_savings.toFixed(4)}</strong>
        </div>
        <div>
  <span>Batch savings</span>
  <strong>${item.batch_savings.toFixed(4)}</strong>
</div>

<div>
  <span>Meterline savings</span>
  <strong>${item.meterline_savings.toFixed(4)}</strong>
</div>
<div>
  <span>Cache savings</span>
  <strong>${item.cache_savings.toFixed(4)}</strong>
</div>
      </div>
    </div>
  ))}
</div>
          </section>
        )}
      </main>
    </div>
  );
}

export default App;
