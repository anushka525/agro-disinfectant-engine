import { useMemo, useState } from 'react'
import './App.css'

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || ''

const initialFormState = {
  predictedLabel: '',
  confidence: '',
  confirmedLabel: '',
  cropStage: '',
  severity: 'moderate',
  affectedAreaPercent: '',
  lastSprayDate: '',
  irrigationType: '',
  soilMoisture: '',
  location: '',
  weatherObservation: '',
  extraSymptoms: '',
}

function App() {
  const [form, setForm] = useState(initialFormState)
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [isLoading, setIsLoading] = useState(false)

  const confidenceValue = useMemo(() => {
    const parsed = Number(form.confidence)
    if (Number.isNaN(parsed) || parsed < 0 || parsed > 1) {
      return null
    }
    return parsed
  }, [form.confidence])

  function onFieldChange(event) {
    const { name, value } = event.target
    setForm((prev) => ({ ...prev, [name]: value }))
  }

  function buildPayload() {
    return {
      module1: {
        predicted_label: form.predictedLabel.trim(),
        confidence: confidenceValue ?? 0,
      },
      user_input: {
        confirmed_label: form.confirmedLabel.trim(),
        crop_stage: form.cropStage.trim(),
        severity: form.severity,
        affected_area_percent: form.affectedAreaPercent ? Number(form.affectedAreaPercent) : null,
        last_spray_date: form.lastSprayDate || null,
        irrigation_type: form.irrigationType.trim(),
        soil_moisture: form.soilMoisture.trim(),
        location: form.location.trim(),
        weather_observation: form.weatherObservation.trim(),
        extra_symptoms: form.extraSymptoms.trim(),
      },
    }
  }

  async function submitRecommendation(event) {
    event.preventDefault()
    setError('')
    setResult(null)

    if (!form.predictedLabel.trim() && !form.confirmedLabel.trim()) {
      setError('Provide at least one label: Module 1 predicted label or confirmed label.')
      return
    }

    if (form.confidence && confidenceValue === null) {
      setError('Confidence must be a number between 0 and 1.')
      return
    }

    setIsLoading(true)
    try {
      const response = await fetch(`${API_BASE_URL}/module2/recommend`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(buildPayload()),
      })
      const data = await response.json()

      if (!response.ok) {
        setError(data.error || 'Unable to get recommendation.')
        return
      }
      setResult(data)
    } catch {
      setError('Could not connect to backend. Make sure Flask server is running on port 5000.')
    } finally {
      setIsLoading(false)
    }
  }

  function loadSample() {
    setForm({
      predictedLabel: 'Tomato_Late_Blight',
      confidence: '0.88',
      confirmedLabel: 'Tomato_Late_Blight',
      cropStage: 'flowering',
      severity: 'moderate',
      affectedAreaPercent: '20',
      lastSprayDate: '2026-04-01',
      irrigationType: 'drip',
      soilMoisture: 'high',
      location: 'District, State',
      weatherObservation: 'recent rainfall and high humidity',
      extraSymptoms: 'brown lesions and leaf wetness',
    })
    setError('')
    setResult(null)
  }

  return (
    <main className="app-shell">
      <header className="hero-block">
        <p className="eyebrow">Sarv Sampoorna Kisan Mitra</p>
        <h1>Module 2 Expert Recommendation Console</h1>
        <p className="subtext">
          Enter Module 1 output, add manual field details, and generate a personalized advisory plan.
        </p>
      </header>

      <section className="panel">
        <div className="panel-head">
          <h2>Intake Form</h2>
          <button type="button" className="ghost-btn" onClick={loadSample}>
            Load Sample
          </button>
        </div>

        <form onSubmit={submitRecommendation} className="form-grid">
          <label>
            Module 1 Predicted Label
            <input
              name="predictedLabel"
              value={form.predictedLabel}
              onChange={onFieldChange}
              placeholder="Tomato_Late_Blight"
            />
          </label>

          <label>
            Confidence (0 to 1)
            <input
              name="confidence"
              type="number"
              min="0"
              max="1"
              step="0.01"
              value={form.confidence}
              onChange={onFieldChange}
              placeholder="0.88"
            />
          </label>

          <label>
            Confirmed Label (manual override)
            <input
              name="confirmedLabel"
              value={form.confirmedLabel}
              onChange={onFieldChange}
              placeholder="Tomato_Late_Blight"
            />
          </label>

          <label>
            Crop Stage
            <input
              name="cropStage"
              value={form.cropStage}
              onChange={onFieldChange}
              placeholder="seedling / vegetative / flowering / fruiting"
            />
          </label>

          <label>
            Severity
            <select name="severity" value={form.severity} onChange={onFieldChange}>
              <option value="mild">Mild</option>
              <option value="moderate">Moderate</option>
              <option value="severe">Severe</option>
            </select>
          </label>

          <label>
            Affected Area (%)
            <input
              name="affectedAreaPercent"
              type="number"
              min="0"
              max="100"
              value={form.affectedAreaPercent}
              onChange={onFieldChange}
              placeholder="20"
            />
          </label>

          <label>
            Last Spray Date
            <input name="lastSprayDate" type="date" value={form.lastSprayDate} onChange={onFieldChange} />
          </label>

          <label>
            Irrigation Type
            <input
              name="irrigationType"
              value={form.irrigationType}
              onChange={onFieldChange}
              placeholder="drip / flood / sprinkler"
            />
          </label>

          <label>
            Soil Moisture
            <input
              name="soilMoisture"
              value={form.soilMoisture}
              onChange={onFieldChange}
              placeholder="low / medium / high"
            />
          </label>

          <label>
            Location
            <input name="location" value={form.location} onChange={onFieldChange} placeholder="District, State" />
          </label>

          <label className="full">
            Weather Observation
            <input
              name="weatherObservation"
              value={form.weatherObservation}
              onChange={onFieldChange}
              placeholder="recent rainfall, high humidity"
            />
          </label>

          <label className="full">
            Extra Symptoms
            <textarea
              name="extraSymptoms"
              value={form.extraSymptoms}
              onChange={onFieldChange}
              rows="3"
              placeholder="Describe visible symptoms"
            />
          </label>

          <div className="actions full">
            <button className="primary-btn" type="submit" disabled={isLoading}>
              {isLoading ? 'Generating...' : 'Get Recommendation'}
            </button>
          </div>
        </form>

        {error && <p className="error">{error}</p>}
      </section>

      <section className="panel">
        <h2>Recommendation Output</h2>

        {!result && <p className="subtext">Submit the form to view recommendation response.</p>}

        {result && (
          <div className="result-grid">
            <div className="result-card">
              <h3>Summary</h3>
              <p>Status: {result.status || 'N/A'}</p>
              <p>Urgency: {result.urgency || 'N/A'}</p>
              <p>Disease: {result.disease_name || 'N/A'}</p>
              <p>Label used: {result.label_used || result.selected_label || 'N/A'}</p>
            </div>

            <div className="result-card full">
              <h3>Structured JSON</h3>
              <pre>{JSON.stringify(result, null, 2)}</pre>
            </div>
          </div>
        )}
      </section>
    </main>
  )
}

export default App
