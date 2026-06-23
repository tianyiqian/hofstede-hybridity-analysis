/* ============================================
   建筑杂糅性指数分析 — 前端逻辑
   调用 FastAPI 后端，非硬编码
   ============================================ */

const API_BASE = 'http://localhost:8000/api';

// 维度标签映射
const DIM_LABELS = {
    pdi: '权力距离 (PDI)',
    idv: '个人主义 (IDV)',
    mas: '男性气质 (MAS)',
    uai: '不确定性规避 (UAI)',
    lto: '长期导向 (LTO)',
    ivr: '放纵倾向 (IVR)',
};

const DIM_KEYS = Object.keys(DIM_LABELS);

// ——— 工具函数 ———
async function apiGet(path) {
    const res = await fetch(`${API_BASE}${path}`);
    if (!res.ok) throw new Error(`API error: ${res.status}`);
    return res.json();
}

async function apiPost(path, body) {
    const res = await fetch(`${API_BASE}${path}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error(`API error: ${res.status}`);
    return res.json();
}

function $(id) { return document.getElementById(id); }

// ——— 全局状态 ———
let scatterChart = null;
let importanceChart = null;
let countriesData = [];

// ——— Tab 切换 ———
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(t => t.classList.remove('active'));
        btn.classList.add('active');
        $(`tab-${btn.dataset.tab}`).classList.add('active');
    });
});

// ——— 初始化 ———
async function init() {
    try {
        // 加载模型信息
        const modelInfo = await apiGet('/model-info');
        renderModelBadge(modelInfo);
        renderModelInfo(modelInfo);
        renderImportanceChart(modelInfo.feature_importance);

        // 加载国家数据
        countriesData = await apiGet('/countries');
        renderTable();
        populateAxisSelects();
        renderInsights();
        initScatterChart();

        // 加载案例
        const cases = await apiGet('/cases');
        renderCases(cases);

    } catch (err) {
        console.error('加载失败:', err);
        $('modelBadge').textContent = '⚠️ 无法连接后端';
        $('tableBody').innerHTML = `<tr><td colspan="9">❌ 后端未启动。请运行 <code>python -m app.main</code></td></tr>`;
    }
}

// ——— 模型徽章 ———
function renderModelBadge(info) {
    const badge = $('modelBadge');
    badge.textContent = `✅ 模型已加载 | R² = ${(info.r2_score || 0).toFixed(3)}`;
}

// ——— 数据表格 ———
function renderTable() {
    const tbody = $('tableBody');
    tbody.innerHTML = countriesData.map(d => `
        <tr>
            <td><strong>${d.country}</strong></td>
            <td>${d.pdi}</td>
            <td>${d.idv}</td>
            <td>${d.mas}</td>
            <td>${d.uai}</td>
            <td>${d.lto}</td>
            <td>${d.ivr}</td>
            <td>${d.hybridity}</td>
            <td>${d.predicted_hybridity.toFixed(1)}</td>
        </tr>
    `).join('');
}

// ——— 轴选择器 ———
function populateAxisSelects() {
    const xSel = $('xAxisSelect');
    const ySel = $('yAxisSelect');
    DIM_KEYS.forEach(key => {
        const label = DIM_LABELS[key];
        xSel.innerHTML += `<option value="${key}">${label}</option>`;
        ySel.innerHTML += `<option value="${key}">${label}</option>`;
    });
    // 默认 X=IDV, Y=杂糅性
    xSel.value = 'idv';
    ySel.value = 'hybridity'; // 特殊处理，hybridity 不在 DIM_KEYS 里
    // 手动加 hybridity 选项
    ySel.innerHTML += `<option value="hybridity" selected>杂糅性指数 (Hybridity)</option>`;

    xSel.addEventListener('change', updateScatter);
    ySel.addEventListener('change', updateScatter);
}

// ——— 散点图 ———
function initScatterChart() {
    const ctx = $('scatterChart').getContext('2d');
    scatterChart = new Chart(ctx, {
        type: 'scatter',
        data: { datasets: [] },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                tooltip: {
                    callbacks: {
                        label: ctx => `${ctx.raw.label}: (${ctx.raw.x}, ${ctx.raw.y})`,
                    }
                }
            },
            scales: {
                x: { title: { display: true, text: 'X 轴' } },
                y: { title: { display: true, text: 'Y 轴' } },
            }
        }
    });
    updateScatter();
}

function updateScatter() {
    const xKey = $('xAxisSelect').value;
    const yKey = $('yAxisSelect').value;

    const data = countriesData.map(d => ({
        x: d[xKey],
        y: d[yKey],
        label: d.country,
    }));

    scatterChart.data.datasets = [{
        label: `${DIM_LABELS[xKey] || xKey} vs ${DIM_LABELS[yKey] || yKey}`,
        data,
        backgroundColor: '#3498db',
        borderColor: '#2980b9',
        borderWidth: 2,
        pointRadius: 6,
        pointHoverRadius: 10,
    }];
    scatterChart.options.scales.x.title.text = DIM_LABELS[xKey] || xKey;
    scatterChart.options.scales.y.title.text = DIM_LABELS[yKey] || yKey;
    scatterChart.update();
}

// ——— 核心发现 ———
function renderInsights() {
    $('insights').innerHTML = `
        <p><strong>核心发现：</strong></p>
        <ul>
            <li><strong>个人主义指数 (IDV)</strong>：与建筑杂糅性呈<strong>强正相关</strong>。IDV 越高，越容易接受多元建筑风格。</li>
            <li><strong>不确定性规避 (UAI)</strong>：呈负相关。UAI 低的文化更敢于混合传统与现代。</li>
            <li><strong>权力距离 (PDI)</strong>：高 PDI 社会可能保留更多传统建筑，但全球化仍推动杂糅。</li>
            <li><strong>基于 ${countriesData.length} 个国家的数据分析。</strong></li>
        </ul>
    `;
}

// ——— 预测表单 ———
$('predictForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const payload = {
        pdi: parseFloat($('inpPdi').value),
        idv: parseFloat($('inpIdv').value),
        mas: parseFloat($('inpMas').value),
        uai: parseFloat($('inpUai').value),
        lto: parseFloat($('inpLto').value),
        ivr: parseFloat($('inpIvr').value),
    };

    try {
        const result = await apiPost('/predict', payload);
        $('predictedValue').textContent = result.predicted_hybridity.toFixed(1);
        $('predictResult').classList.remove('hidden');

        // 特征重要性
        const impList = $('importanceList');
        impList.innerHTML = result.feature_importance
            .map((f, i) =>
                `<li>${i + 1}. ${DIM_LABELS[f.feature] || f.feature}：${(f.importance * 100).toFixed(1)}%</li>`
            ).join('');

        // 决策路径
        const pathList = $('decisionPath');
        if (result.path) {
            pathList.innerHTML = result.path
                .map(p => `<li>${p}</li>`)
                .join('');
        } else {
            pathList.innerHTML = '<li>（路径信息不可用）</li>';
        }
    } catch (err) {
        alert('预测失败：' + err.message);
    }
});

// ——— 模型信息 ———
function renderModelInfo(info) {
    $('modelInfo').innerHTML = `
        <div class="model-info-grid">
            <div class="model-info-item">
                <div class="value">${info.n_samples}</div>
                <div class="label">样本数</div>
            </div>
            <div class="model-info-item">
                <div class="value">${info.n_features}</div>
                <div class="label">特征数</div>
            </div>
            <div class="model-info-item">
                <div class="value">${info.max_depth}</div>
                <div class="label">最大深度</div>
            </div>
            <div class="model-info-item">
                <div class="value">${info.n_leaves}</div>
                <div class="label">叶子节点数</div>
            </div>
            <div class="model-info-item">
                <div class="value">${(info.r2_score || 0).toFixed(4)}</div>
                <div class="label">R² 分数</div>
            </div>
            <div class="model-info-item">
                <div class="value">${(info.mse || 0).toFixed(2)}</div>
                <div class="label">均方误差 (MSE)</div>
            </div>
        </div>
        <p><strong>算法：</strong>DecisionTreeRegressor (scikit-learn)</p>
        <p><strong>特征列：</strong>${info.feature_names.map(f => DIM_LABELS[f] || f).join('、')}</p>
    `;

    // 决策树文本
    $('treeText').textContent = info.tree_text || '（无文本表示）';
}

// ——— 特征重要性图 ———
function renderImportanceChart(importance) {
    const ctx = $('importanceChart').getContext('2d');
    const labels = importance.map(f => DIM_LABELS[f.feature] || f.feature);
    const values = importance.map(f => f.importance);

    importanceChart = new Chart(ctx, {
        type: 'bar',
        data: {
            labels,
            datasets: [{
                label: '特征重要性',
                data: values,
                backgroundColor: ['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6', '#1abc9c'],
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            indexAxis: 'y',
            plugins: {
                legend: { display: false },
            },
            scales: {
                x: {
                    beginAtZero: true,
                    title: { display: true, text: '重要性' },
                }
            }
        }
    });
}

// ——— 案例 ———
function renderCases(cases) {
    const container = $('casesContainer');
    container.innerHTML = cases.map(c => `
        <div class="case-card">
            <h3>${c.name}</h3>
            <div class="score">杂糅指数：${c.hybridity_score}</div>
            <p>${c.description}</p>
            <div class="influences">
                ${c.influences.map(i => `<span>${i}</span>`).join('')}
            </div>
        </div>
    `).join('');
}

// ——— 启动 ———
document.addEventListener('DOMContentLoaded', init);
