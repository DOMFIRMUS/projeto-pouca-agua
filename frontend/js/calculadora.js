const API_BASE_URL = 'http://localhost:5000/api';

document.getElementById('calc-form').addEventListener('submit', async function(e) {
    e.preventDefault();

    // Get basic parameters
    const diametro = parseFloat(document.getElementById('diametro_mm').value);
    const vazao = parseFloat(document.getElementById('vazao_gotejador_lh').value);
    const espacamento = parseFloat(document.getElementById('espacamento_m').value);
    const comprimento = parseFloat(document.getElementById('comprimento_m').value);

    // Get advanced parameters
    const so = document.getElementById('declividade_so').value;
    const k_linha = document.getElementById('k_linha').value;

    const payload = {
        diametro_mm: diametro,
        vazao_gotejador_lh: vazao,
        espacamento_m: espacamento,
        comprimento_m: comprimento
    };

    if (so && k_linha) {
        payload.So = parseFloat(so);
        payload.k_linha = parseFloat(k_linha);
        payload.L_estimado = comprimento; // Often the estimated L is the actual L in simple mode
    }

    try {
        const response = await fetch(`${API_BASE_URL}/hidraulica`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
            alert("Erro: " + (data.erro || "Falha na requisição."));
            return;
        }

        displayResults(data);

    } catch (error) {
        console.error("Fetch error:", error);
        alert("Erro ao conectar com o servidor.");
    }
});

function displayResults(data) {
    const resultsCard = document.getElementById('results-card');
    const resultsContent = document.getElementById('results-content');

    let html = '';

    // Render basic hydraulic results
    if (data.perda_carga_total_hf_mca !== undefined) {
        html += `<div class="result-item">Perda de Carga Total: <span style="color:var(--color-critical)">${data.perda_carga_total_hf_mca.toFixed(2)} mca</span></div>`;
    }

    if (data.vazao_total_sistema_l_s !== undefined) {
        html += `<div class="result-item">Vazão Total no Trecho: <span>${data.vazao_total_sistema_l_s.toFixed(4)} L/s</span></div>`;
    }

    if (data.fator_christiansen !== undefined) {
        html += `<div class="result-item">Fator Christiansen (F): <span>${data.fator_christiansen.toFixed(3)}</span></div>`;
    }

    if (data.fator_atrito_f !== undefined) {
        html += `<div class="result-item">Fator de Atrito (f): <span>${data.fator_atrito_f.toFixed(4)}</span></div>`;
    }

    // Render classification if it exists
    if (data.classificacao !== undefined) {
        html += `<hr style="margin: 1rem 0; border: 0; border-top: 1px dashed #ccc;">`;
        html += `<h4>Perfil Topográfico</h4>`;
        html += `<div class="result-item">Classificação da Pendente: <span style="color:var(--color-ideal)">${data.classificacao}</span></div>`;
    }

    if (data.numero_reynolds !== undefined) {
        html += `<div class="result-item">Regime de Escoamento (Reynolds): <span>${data.numero_reynolds.toFixed(0)}</span></div>`;
    }

    resultsContent.innerHTML = html;
    resultsCard.classList.add('active');
}
