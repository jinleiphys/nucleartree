/**
 * D3.js interactive tree visualization for academic genealogy.
 */
(function () {
    const container = document.getElementById('tree-container');
    const svg = d3.select('#tree-svg');
    const loading = document.getElementById('tree-loading');
    const tooltip = document.getElementById('tree-tooltip');

    let treeData = null;
    let focusId = null;
    let zoomBehavior;
    let g; // main group for transform

    // Color map for relationship types
    const relColors = {
        phd_advisor: '#1e2589',
        postdoc_mentor: '#22c55e',
        master_advisor: '#f59e0b',
    };

    // Institution color scale
    const instColorScale = d3.scaleOrdinal(d3.schemeTableau10);

    function init() {
        const rootParam = ROOT_ID ? `?root=${ROOT_ID}` : '';
        fetch(`/tree/api/data${rootParam}`)
            .then(r => r.json())
            .then(data => {
                if (data.error) {
                    loading.innerHTML = `<p class="text-gray-500">${data.error}</p>`;
                    return;
                }
                treeData = data.tree;
                focusId = data.focus_id;
                loading.style.display = 'none';
                renderTree();
            })
            .catch(err => {
                loading.innerHTML = `<p class="text-red-500">Error loading tree data.</p>`;
                console.error(err);
            });
    }

    function renderTree() {
        const width = container.clientWidth;
        const height = container.clientHeight;

        svg.attr('viewBox', [0, 0, width, height]);

        // Setup zoom
        zoomBehavior = d3.zoom()
            .scaleExtent([0.1, 4])
            .on('zoom', (event) => {
                g.attr('transform', event.transform);
            });
        svg.call(zoomBehavior);

        g = svg.append('g');

        // Create hierarchy
        const root = d3.hierarchy(treeData, d => d.children);

        // Tree layout
        const treeLayout = d3.tree()
            .nodeSize([180, 120])
            .separation((a, b) => a.parent === b.parent ? 1 : 1.2);

        treeLayout(root);

        // Center the tree
        const centerX = width / 2;
        const centerY = 60;

        // Links
        g.selectAll('.tree-link')
            .data(root.links())
            .enter()
            .append('path')
            .attr('class', d => {
                const relType = d.target.data.relationship_type || 'phd_advisor';
                return `tree-link tree-link--${relType}`;
            })
            .attr('d', d3.linkVertical()
                .x(d => d.x + centerX)
                .y(d => d.y + centerY))
            .attr('stroke', d => {
                const relType = d.target.data.relationship_type || 'phd_advisor';
                return relColors[relType] || '#1e2589';
            });

        // Nodes
        const nodes = g.selectAll('.tree-node')
            .data(root.descendants())
            .enter()
            .append('g')
            .attr('class', d => {
                let cls = 'tree-node';
                if (d.data.id === focusId) cls += ' tree-node--focus';
                return cls;
            })
            .attr('transform', d => `translate(${d.x + centerX},${d.y + centerY})`);

        // Node circles
        nodes.append('circle')
            .attr('r', 8)
            .attr('fill', d => {
                const inst = d.data.institution || 'Unknown';
                return instColorScale(inst);
            })
            .attr('stroke', d => d.data.id === focusId ? '#f59e0b' : '#fff')
            .on('click', (event, d) => toggleChildren(event, d))
            .on('dblclick', (event, d) => {
                window.location.href = `/researcher/${d.data.id}`;
            })
            .on('mouseover', (event, d) => showTooltip(event, d.data))
            .on('mouseout', () => hideTooltip());

        // Node labels
        nodes.append('text')
            .attr('dy', -14)
            .attr('text-anchor', 'middle')
            .text(d => {
                const name = d.data.name || '';
                return name.length > 20 ? name.slice(0, 18) + '...' : name;
            });

        // Initial transform to center root
        const initialTransform = d3.zoomIdentity.translate(0, 20);
        svg.call(zoomBehavior.transform, initialTransform);
    }

    function toggleChildren(event, d) {
        event.stopPropagation();
        if (d.children) {
            d._children = d.children;
            d.children = null;
        } else if (d._children) {
            d.children = d._children;
            d._children = null;
        }
        // Re-render
        g.selectAll('*').remove();
        renderTreeFromRoot(d.ancestors().pop());
    }

    function renderTreeFromRoot(root) {
        const width = container.clientWidth;
        const height = container.clientHeight;
        const centerX = width / 2;
        const centerY = 60;

        const treeLayout = d3.tree()
            .nodeSize([180, 120])
            .separation((a, b) => a.parent === b.parent ? 1 : 1.2);

        treeLayout(root);

        // Links
        g.selectAll('.tree-link')
            .data(root.links())
            .enter()
            .append('path')
            .attr('class', d => {
                const relType = d.target.data.relationship_type || 'phd_advisor';
                return `tree-link tree-link--${relType}`;
            })
            .attr('d', d3.linkVertical()
                .x(d => d.x + centerX)
                .y(d => d.y + centerY))
            .attr('stroke', d => {
                const relType = d.target.data.relationship_type || 'phd_advisor';
                return relColors[relType] || '#1e2589';
            });

        // Nodes
        const nodes = g.selectAll('.tree-node')
            .data(root.descendants())
            .enter()
            .append('g')
            .attr('class', d => {
                let cls = 'tree-node';
                if (d.data.id === focusId) cls += ' tree-node--focus';
                return cls;
            })
            .attr('transform', d => `translate(${d.x + centerX},${d.y + centerY})`);

        nodes.append('circle')
            .attr('r', 8)
            .attr('fill', d => instColorScale(d.data.institution || 'Unknown'))
            .attr('stroke', d => d.data.id === focusId ? '#f59e0b' : '#fff')
            .on('click', (event, d) => toggleChildren(event, d))
            .on('dblclick', (event, d) => { window.location.href = `/researcher/${d.data.id}`; })
            .on('mouseover', (event, d) => showTooltip(event, d.data))
            .on('mouseout', () => hideTooltip());

        nodes.append('text')
            .attr('dy', -14)
            .attr('text-anchor', 'middle')
            .text(d => {
                const name = d.data.name || '';
                return name.length > 20 ? name.slice(0, 18) + '...' : name;
            });
    }

    function showTooltip(event, data) {
        document.getElementById('tooltip-name').textContent = data.name + (data.name_zh ? ` (${data.name_zh})` : '');
        document.getElementById('tooltip-institution').textContent = data.institution || '';
        document.getElementById('tooltip-position').textContent = data.position || '';
        tooltip.style.left = (event.pageX + 15) + 'px';
        tooltip.style.top = (event.pageY - 10) + 'px';
        tooltip.classList.remove('hidden');
    }

    function hideTooltip() {
        tooltip.classList.add('hidden');
    }

    // Global controls
    window.zoomIn = function () {
        svg.transition().duration(300).call(zoomBehavior.scaleBy, 1.3);
    };
    window.zoomOut = function () {
        svg.transition().duration(300).call(zoomBehavior.scaleBy, 0.7);
    };
    window.fitTree = function () {
        const bounds = g.node().getBBox();
        const width = container.clientWidth;
        const height = container.clientHeight;
        const scale = Math.min(width / bounds.width, height / bounds.height) * 0.9;
        const tx = width / 2 - (bounds.x + bounds.width / 2) * scale;
        const ty = height / 2 - (bounds.y + bounds.height / 2) * scale;
        svg.transition().duration(500).call(
            zoomBehavior.transform,
            d3.zoomIdentity.translate(tx, ty).scale(scale)
        );
    };
    window.resetTree = function () {
        svg.transition().duration(500).call(
            zoomBehavior.transform,
            d3.zoomIdentity.translate(0, 20)
        );
    };

    // Distance calculator
    window.calcDistance = function () {
        const a = document.getElementById('dist-a').value;
        const b = document.getElementById('dist-b').value;
        const resultEl = document.getElementById('distance-result');
        if (!a || !b) {
            resultEl.textContent = 'Enter two researcher IDs';
            return;
        }
        fetch(`/tree/api/distance?a=${a}&b=${b}`)
            .then(r => r.json())
            .then(data => {
                if (data.distance >= 0) {
                    const names = data.path.map(p => p.name).join(' → ');
                    resultEl.textContent = `Distance: ${data.distance} (${names})`;
                } else {
                    resultEl.textContent = data.message || 'No connection found';
                }
            })
            .catch(() => { resultEl.textContent = 'Error calculating distance'; });
    };

    // Initialize
    init();
})();
