import { useState, useEffect } from 'react';

function App() {
  const [data, setData] = useState([
    { id: 1, marca: 'Seat', modelo: 'León', año: 2019, precio: 15400, estado: 'Excelente' },
    { id: 2, marca: 'Volkswagen', modelo: 'Golf', año: 2021, precio: 22100, estado: 'Bueno' },
    { id: 3, marca: 'Audi', modelo: 'A3', año: 2018, precio: 18500, estado: 'Desgaste Leve' },
    { id: 4, marca: 'BMW', modelo: 'Serie 1', año: 2022, precio: 28900, estado: 'Excelente' },
  ]);

  const [scraping, setScraping] = useState(false);

  const mockScrape = () => {
    setScraping(true);
    setTimeout(() => {
      setScraping(false);
      setData(prev => [
        { id: prev.length + 1, marca: 'Mercedes', modelo: 'Clase A', año: 2023, precio: 31000, estado: 'Como Nuevo' },
        ...prev
      ]);
    }, 2000);
  };

  return (
    <div className="container">
      <header className="topbar animate-fade-in">
        <h1 className="title-gradient">VO Market Insights</h1>
        <button className="btn-primary" onClick={mockScrape} disabled={scraping}>
          {scraping ? 'Analizando mercado...' : 'Iniciar Nuevo Scaneo'}
        </button>
      </header>

      <div className="dashboard-grid">
        <div className="stat-card glass-panel animate-fade-in" style={{ animationDelay: '0.1s' }}>
          <div className="stat-label">Precio Medio Mercado</div>
          <div className="stat-value">€21,250</div>
          <div className="stat-trend trend-down">
            ↓ 2.4% vs mes anterior
          </div>
        </div>

        <div className="stat-card glass-panel animate-fade-in" style={{ animationDelay: '0.2s' }}>
          <div className="stat-label">Anuncios Analizados</div>
          <div className="stat-value">{data.length * 142}</div>
          <div className="stat-trend trend-up">
            ↑ 12% vs semana anterior
          </div>
        </div>

        <div className="stat-card glass-panel animate-fade-in" style={{ animationDelay: '0.3s' }}>
          <div className="stat-label">Oportunidades (IA)</div>
          <div className="stat-value">7</div>
          <div className="stat-trend trend-up">
            Chollos detectados hoy
          </div>
        </div>
      </div>

      <div className="glass-panel animate-fade-in" style={{ marginTop: '2rem', padding: '1.5rem', animationDelay: '0.4s' }}>
        <h2 style={{ margin: '0 0 1rem 0', fontWeight: 600 }}>Últimos Vehículos Extraídos</h2>
        <table className="data-table">
          <thead>
            <tr>
              <th>MARCA / MODELO</th>
              <th>AÑO</th>
              <th>PRECIO</th>
              <th>ESTADO (Según IA)</th>
            </tr>
          </thead>
          <tbody>
            {data.map((car, index) => (
              <tr key={car.id} style={{ animationDelay: `${0.5 + (index * 0.1)}s` }} className="animate-fade-in">
                <td style={{ fontWeight: 500 }}>{car.marca} {car.modelo}</td>
                <td>{car.año}</td>
                <td style={{ color: 'var(--accent)', fontWeight: 600 }}>€{car.precio.toLocaleString()}</td>
                <td><span className="status-badge">{car.estado}</span></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}

export default App;
