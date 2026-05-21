/**
 * Visual Editor Overlay
 * Allows direct on-page editing plus fast AI regeneration of one selected section.
 */
(function() {
    const STYLES_ID = 'ai-editor-styles';
    if (document.getElementById(STYLES_ID)) return;

    const textSelectors = 'h1, h2, h3, h4, h5, h6, p, span, a, li, blockquote';
    const sectionSelectors = 'main section, body > section, header, footer';
    const apiOrigin = window.location.protocol === 'file:' ? 'http://127.0.0.1:5001' : '';

    const style = document.createElement('style');
    style.id = STYLES_ID;
    style.innerHTML = `
        #ai-editor-bar {
            position: fixed;
            top: 20px;
            left: 50%;
            transform: translateX(-50%);
            z-index: 999999;
            background: rgba(0, 0, 0, 0.88);
            backdrop-filter: blur(10px);
            padding: 10px 18px;
            border-radius: 999px;
            border: 1px solid rgba(255, 255, 255, 0.12);
            display: flex;
            align-items: center;
            gap: 12px;
            box-shadow: 0 12px 36px rgba(0,0,0,0.45);
            color: white;
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        .ai-editor-status {
            font-size: 11px;
            opacity: 0.58;
            text-transform: uppercase;
            letter-spacing: 0.1em;
            white-space: nowrap;
        }
        .ai-editor-btn,
        .ai-inline-btn {
            border: 1px solid rgba(255, 255, 255, 0.18);
            color: white;
            background: rgba(255,255,255,0.04);
            border-radius: 999px;
            font-size: 12px;
            font-weight: 700;
            cursor: pointer;
            transition: background 0.18s ease, color 0.18s ease, border-color 0.18s ease, opacity 0.18s ease;
            font-family: inherit;
        }
        .ai-editor-btn {
            padding: 7px 15px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }
        .ai-editor-btn:hover,
        .ai-inline-btn:hover {
            background: white;
            color: black;
        }
        .ai-editor-btn.save,
        .ai-inline-btn.primary {
            background: #3B82F6;
            border-color: #3B82F6;
        }
        .ai-editor-btn.save:hover,
        .ai-inline-btn.primary:hover {
            background: #2563EB;
            color: white;
        }
        .ai-inline-btn.danger:hover {
            background: #EF4444;
            border-color: #EF4444;
            color: white;
        }
        .ai-editor-btn:disabled,
        .ai-inline-btn:disabled {
            opacity: 0.5;
            cursor: wait;
        }

        [contenteditable="true"]:hover {
            outline: 2px dashed rgba(59, 130, 246, 0.45);
            background: rgba(59, 130, 246, 0.05);
            cursor: text;
        }
        [contenteditable="true"]:focus {
            outline: 2px solid #3B82F6;
            background: transparent;
        }
        img.ai-editable-img:hover {
            outline: 3px solid #10B981;
            cursor: pointer;
            filter: brightness(0.85);
        }
        img.ai-editable-img {
            pointer-events: auto !important;
        }
        .ai-section-selected {
            outline: 3px solid #8B5CF6 !important;
            outline-offset: 3px;
        }
        .ai-section-preview {
            outline: 3px solid #10B981 !important;
            outline-offset: 3px;
        }
        .ai-section-busy {
            pointer-events: none;
            user-select: none;
        }
        .ai-section-busy::after {
            content: "";
            position: absolute;
            inset: 0;
            z-index: 999990;
            background: rgba(3, 7, 18, 0.58);
            backdrop-filter: blur(2px);
        }
        .ai-section-loader {
            position: absolute;
            inset-inline-start: 50%;
            top: 50%;
            transform: translate(-50%, -50%);
            z-index: 999991;
            display: flex;
            align-items: center;
            gap: 10px;
            background: rgba(0, 0, 0, 0.88);
            color: white;
            border: 1px solid rgba(255,255,255,0.14);
            border-radius: 999px;
            padding: 12px 16px;
            font: 700 12px/1 system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            box-shadow: 0 14px 36px rgba(0,0,0,0.4);
        }
        .ai-spinner {
            width: 14px;
            height: 14px;
            border: 2px solid rgba(255,255,255,0.28);
            border-top-color: white;
            border-radius: 50%;
            animation: ai-spin 0.8s linear infinite;
        }
        @keyframes ai-spin { to { transform: rotate(360deg); } }

        .ai-inline-panel {
            position: absolute;
            top: 12px;
            right: 12px;
            z-index: 999992;
            width: min(420px, calc(100% - 24px));
            color: white;
            background: rgba(6, 8, 16, 0.94);
            border: 1px solid rgba(255,255,255,0.16);
            border-radius: 14px;
            padding: 14px;
            box-shadow: 0 20px 50px rgba(0,0,0,0.42);
            backdrop-filter: blur(16px);
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            text-align: left;
            direction: ltr;
        }
        .ai-inline-panel[data-placement="before"] {
            top: auto;
            bottom: calc(100% + 12px);
        }
        .ai-inline-title {
            display: flex;
            justify-content: space-between;
            gap: 12px;
            align-items: flex-start;
            margin-bottom: 9px;
        }
        .ai-inline-kicker {
            display: block;
            margin-bottom: 3px;
            color: rgba(255,255,255,0.46);
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 0.13em;
            text-transform: uppercase;
        }
        .ai-inline-section {
            font-size: 12px;
            line-height: 1.35;
            color: rgba(255,255,255,0.78);
            word-break: break-word;
        }
        .ai-inline-close {
            flex: 0 0 auto;
            border: 0;
            background: transparent;
            color: rgba(255,255,255,0.64);
            cursor: pointer;
            font-size: 20px;
            line-height: 1;
            padding: 0 2px;
        }
        .ai-inline-panel textarea {
            display: block;
            width: 100%;
            min-height: 92px;
            max-height: 190px;
            resize: vertical;
            box-sizing: border-box;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.16);
            background: rgba(255,255,255,0.08);
            color: white;
            padding: 10px;
            font: 12px/1.45 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
            outline: none;
        }
        .ai-inline-panel textarea:focus {
            border-color: rgba(59,130,246,0.85);
        }
        .ai-inline-actions {
            display: flex;
            gap: 8px;
            align-items: center;
            margin-top: 10px;
        }
        .ai-inline-btn {
            padding: 8px 12px;
        }
        .ai-inline-message {
            margin-top: 9px;
            color: rgba(255,255,255,0.58);
            font-size: 11px;
            line-height: 1.35;
        }
        .ai-inline-message.error {
            color: #FCA5A5;
        }
        .ai-inline-message.success {
            color: #86EFAC;
        }
        .ai-add-control-wrap {
            position: absolute;
            left: 50%;
            transform: translateX(-50%);
            z-index: 999989;
            display: flex;
            gap: 8px;
            pointer-events: auto;
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        .ai-add-control-wrap.top { top: 8px; }
        .ai-add-control-wrap.bottom { bottom: 8px; }
        .ai-add-section-btn {
            border: 1px solid rgba(255,255,255,0.24);
            background: rgba(6, 8, 16, 0.9);
            color: white;
            border-radius: 999px;
            padding: 7px 11px;
            font-size: 11px;
            font-weight: 800;
            cursor: pointer;
            box-shadow: 0 10px 26px rgba(0,0,0,0.35);
            backdrop-filter: blur(12px);
        }
        .ai-add-section-btn:hover {
            background: #3B82F6;
            border-color: #3B82F6;
        }
        .ai-section-manager {
            position: fixed;
            right: 18px;
            top: 92px;
            z-index: 999988;
            width: min(280px, calc(100vw - 36px));
            max-height: calc(100vh - 118px);
            overflow: auto;
            color: white;
            background: rgba(6, 8, 16, 0.92);
            border: 1px solid rgba(255,255,255,0.14);
            border-radius: 14px;
            padding: 12px;
            box-shadow: 0 18px 44px rgba(0,0,0,0.38);
            backdrop-filter: blur(16px);
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            direction: ltr;
            text-align: left;
            display: none;
        }
        .ai-section-manager.open { display: block; }
        .ai-section-manager h3 {
            margin: 0 0 10px;
            font-size: 12px;
            letter-spacing: 0.1em;
            text-transform: uppercase;
        }
        .ai-section-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
            padding: 9px 0;
            border-top: 1px solid rgba(255,255,255,0.1);
        }
        .ai-section-row:first-of-type { border-top: 0; }
        .ai-section-row-label {
            min-width: 0;
            font-size: 11px;
            line-height: 1.3;
            color: rgba(255,255,255,0.74);
            overflow: hidden;
            text-overflow: ellipsis;
            white-space: nowrap;
        }
        .ai-section-row-label.is-hidden { color: rgba(255,255,255,0.42); }
        .ai-hidden-section-placeholder {
            position: relative;
            z-index: 2;
            margin: 8px 0;
            padding: 14px;
            border: 1px dashed rgba(139,92,246,0.72);
            background: rgba(139,92,246,0.1);
            color: white;
            font: 700 12px/1.3 system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            text-align: center;
        }
        .ai-image-panel {
            position: fixed;
            z-index: 1000000;
            width: min(380px, calc(100vw - 28px));
            background: rgba(6, 8, 16, 0.96);
            color: white;
            border: 1px solid rgba(255,255,255,0.16);
            border-radius: 14px;
            padding: 14px;
            box-shadow: 0 20px 50px rgba(0,0,0,0.45);
            backdrop-filter: blur(16px);
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
            direction: ltr;
            text-align: left;
        }
        .ai-image-panel label {
            display: block;
            margin: 10px 0 6px;
            color: rgba(255,255,255,0.55);
            font-size: 10px;
            font-weight: 800;
            letter-spacing: 0.12em;
            text-transform: uppercase;
        }
        .ai-image-panel input,
        .ai-image-panel textarea {
            width: 100%;
            box-sizing: border-box;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.16);
            background: rgba(255,255,255,0.08);
            color: white;
            padding: 9px;
            font: 12px/1.4 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
            outline: none;
        }
        .ai-image-panel textarea {
            min-height: 86px;
            resize: vertical;
        }
        .ai-image-actions {
            display: flex;
            flex-wrap: wrap;
            gap: 8px;
            margin-top: 10px;
        }

        .ai-modal-overlay {
            position: fixed;
            inset: 0;
            background: rgba(0,0,0,0.5);
            z-index: 999999;
            display: none;
            backdrop-filter: blur(5px);
        }
        .ai-modal-overlay.open { display: block; }
        .ai-modal {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            background: #111;
            color: white;
            padding: 24px;
            border-radius: 16px;
            z-index: 1000000;
            box-shadow: 0 20px 40px rgba(0,0,0,0.5);
            display: none;
            border: 1px solid rgba(255,255,255,0.1);
            min-width: 320px;
            max-width: min(560px, calc(100vw - 32px));
            font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        .ai-modal.open { display: block; }
        .ai-modal-header { font-size: 16px; font-weight: 700; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; }
        .ai-modal-close { background: none; border: none; color: white; cursor: pointer; font-size: 20px; }
        .ai-input-group { margin-bottom: 16px; }
        .ai-input-group label { display: block; margin-bottom: 8px; font-size: 12px; opacity: 0.8; }
        .ai-input-group input,
        .ai-input-group textarea {
            width: 100%;
            box-sizing: border-box;
            padding: 8px;
            border-radius: 8px;
            border: 1px solid rgba(255,255,255,0.2);
            background: rgba(255,255,255,0.1);
            color: white;
            font-family: inherit;
        }
        .ai-input-group textarea { height: 120px; resize: vertical; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 12px; }
        .ai-modal-apply {
            background: #3B82F6;
            color: white;
            border: none;
            padding: 9px 16px;
            border-radius: 8px;
            cursor: pointer;
            width: 100%;
            font-weight: 700;
        }
    `;
    document.head.appendChild(style);

    const bar = document.createElement('div');
    bar.id = 'ai-editor-bar';
    bar.innerHTML = `
        <div class="ai-editor-status" id="ai-editor-status">Edit Mode Off</div>
        <button class="ai-editor-btn" id="ai-toggle-edit">Start Editing</button>
        <button class="ai-editor-btn" id="ai-toggle-theme">Theme</button>
        <button class="ai-editor-btn save" id="ai-save-edit" style="display:none">Save Changes</button>
    `;
    document.body.appendChild(bar);

    const sectionManager = document.createElement('div');
    sectionManager.className = 'ai-section-manager';
    sectionManager.innerHTML = '<h3>Sections</h3><div data-ai-section-list></div>';
    document.body.appendChild(sectionManager);

    const modalOverlay = document.createElement('div');
    modalOverlay.className = 'ai-modal-overlay';
    document.body.appendChild(modalOverlay);

    const modal = document.createElement('div');
    modal.className = 'ai-modal';
    modal.innerHTML = `
        <div class="ai-modal-header">
            <span>Global Theme Tweaks</span>
            <button class="ai-modal-close" type="button">&times;</button>
        </div>
        <div class="ai-input-group">
            <label>Heading Font (e.g. Playfair Display)</label>
            <input type="text" id="ai-font-heading" placeholder="Leave empty to keep default">
        </div>
        <div class="ai-input-group">
            <label>Body Font (e.g. Inter)</label>
            <input type="text" id="ai-font-body" placeholder="Leave empty to keep default">
        </div>
        <div class="ai-input-group">
            <label>Custom CSS Overrides</label>
            <textarea id="ai-custom-css" placeholder="e.g. .bg-burgundy { background-color: #ff0000 !important; }"></textarea>
        </div>
        <button class="ai-modal-apply" id="ai-apply-theme" type="button">Apply Theme</button>
    `;
    document.body.appendChild(modal);

    const themeOverridesId = 'ai-theme-overrides-style';
    let themeOverrides = document.getElementById(themeOverridesId);
    if (!themeOverrides) {
        themeOverrides = document.createElement('style');
        themeOverrides.id = themeOverridesId;
        document.head.appendChild(themeOverrides);
    }

    const statusLabel = document.getElementById('ai-editor-status');
    const toggleBtn = document.getElementById('ai-toggle-edit');
    const themeBtn = document.getElementById('ai-toggle-theme');
    const saveBtn = document.getElementById('ai-save-edit');

    let isEditing = false;
    let activeSection = null;
    let inlinePanel = null;
    let loader = null;
    let isRegenerating = false;
    let pendingPreview = null;
    let hasUnsavedChanges = false;
    let requiresFullDomSave = false;
    const dirtySections = new Map();
    const dirtyInsertions = [];
    const visibilityChanges = new Map();
    let activeImage = null;
    let imagePanel = null;
    let addControls = null;
    let hoveredSection = null;

    function isEditorElement(el) {
        return Boolean(el.closest('#ai-editor-bar, .ai-modal, .ai-modal-overlay, .ai-inline-panel, .ai-section-loader, .ai-image-panel, .ai-add-controls, .ai-add-control-wrap, .ai-section-manager, .ai-hidden-section-placeholder'));
    }

    function getManageableSections() {
        return Array.from(document.querySelectorAll(sectionSelectors)).filter(section => {
            if (section.closest('#ai-editor-bar, .ai-modal, .ai-inline-panel, .ai-section-manager')) return false;
            if (section.parentElement && section.parentElement.closest('section')) return false;
            return true;
        });
    }

    function getEditableSections() {
        return getManageableSections().filter(section => {
            if (section.closest('#ai-editor-bar, .ai-modal, .ai-inline-panel')) return false;
            if (section.parentElement && section.parentElement.closest('section')) return false;
            const computed = window.getComputedStyle(section);
            return computed.display !== 'none' && computed.visibility !== 'hidden';
        });
    }

    function getEditableSectionFromTarget(target) {
        return getEditableSections().find(section => section.contains(target)) || null;
    }

    function ensurePositioned(section) {
        const computed = window.getComputedStyle(section);
        if (computed.position === 'static') section.style.position = 'relative';
    }

    function getSectionLabel(section) {
        if (!section) return 'No section selected';
        const id = section.getAttribute('id');
        const label = section.getAttribute('aria-label') || section.dataset.screenLabel || section.dataset.section;
        const heading = section.querySelector('h1, h2, h3');
        const headingText = heading ? heading.textContent.trim().replace(/\s+/g, ' ').slice(0, 80) : '';
        return [
            id ? `id: ${id}` : 'id: none',
            label ? `label: ${label}` : '',
            headingText ? `heading: ${headingText}` : ''
        ].filter(Boolean).join(' | ');
    }

    function setPanelMessage(message, kind) {
        if (!inlinePanel) return;
        const node = inlinePanel.querySelector('.ai-inline-message');
        node.textContent = message || '';
        node.classList.remove('error', 'success');
        if (kind) node.classList.add(kind);
    }

    function clearLoader() {
        if (loader && loader.parentNode) loader.remove();
        loader = null;
        if (activeSection) activeSection.classList.remove('ai-section-busy');
    }

    function setLoader(section, message) {
        clearLoader();
        ensurePositioned(section);
        section.classList.add('ai-section-busy');
        loader = document.createElement('div');
        loader.className = 'ai-section-loader';
        loader.innerHTML = `<span class="ai-spinner"></span><span>${message}</span>`;
        section.appendChild(loader);
    }

    function setRegenerateDisabled(disabled) {
        if (!inlinePanel) return;
        const buttons = inlinePanel.querySelectorAll('button, textarea');
        buttons.forEach(el => { el.disabled = disabled; });
    }

    function markDirty(scope, section) {
        hasUnsavedChanges = true;
        if (scope === 'section' && section) {
            const sectionId = section.getAttribute('id');
            if (sectionId) {
                const pendingInsertion = dirtyInsertions.find(item => item.section_id === sectionId);
                if (pendingInsertion) {
                    pendingInsertion.section_html = cloneWithoutEditorArtifacts(section).outerHTML;
                    saveBtn.style.display = 'block';
                    return;
                }
                dirtySections.set(sectionId, {
                    filename: window.location.pathname.split('/').pop() || 'index.html',
                    section_id: sectionId,
                    section_html: cloneWithoutEditorArtifacts(section).outerHTML
                });
            } else {
                requiresFullDomSave = true;
            }
        } else {
            requiresFullDomSave = true;
        }
        saveBtn.style.display = 'block';
    }

    function markInsertionDirty(payload) {
        hasUnsavedChanges = true;
        dirtyInsertions.push(payload);
        saveBtn.style.display = 'block';
    }

    function markVisibilityDirty(section, hidden) {
        const sectionId = section ? section.getAttribute('id') : '';
        if (!sectionId) {
            markDirty('full');
            return;
        }
        const pendingInsertion = dirtyInsertions.find(item => item.section_id === sectionId);
        if (pendingInsertion) {
            pendingInsertion.section_html = cloneWithoutEditorArtifacts(section).outerHTML;
        } else {
            visibilityChanges.set(sectionId, {
                filename: window.location.pathname.split('/').pop() || 'index.html',
                section_id: sectionId,
                hidden
            });
        }
        hasUnsavedChanges = true;
        saveBtn.style.display = 'block';
    }

    function cloneWithoutEditorArtifacts(node) {
        const clone = node.cloneNode(true);
        clone.querySelectorAll('#ai-editor-bar, #ai-editor-styles, .ai-modal, .ai-modal-overlay, .ai-inline-panel, .ai-image-panel, .ai-section-loader, .ai-add-controls, .ai-add-control-wrap, .ai-section-manager, .ai-hidden-section-placeholder').forEach(el => el.remove());
        clone.classList.remove('ai-section-selected', 'ai-section-preview', 'ai-section-busy');
        clone.querySelectorAll('.ai-section-selected, .ai-section-preview, .ai-section-busy').forEach(el => {
            el.classList.remove('ai-section-selected', 'ai-section-preview', 'ai-section-busy');
        });
        clone.querySelectorAll('.ai-editable-img').forEach(el => el.classList.remove('ai-editable-img'));
        clone.querySelectorAll('[contenteditable]').forEach(el => el.removeAttribute('contenteditable'));
        clone.querySelectorAll('[data-ai-hidden-local]').forEach(el => el.removeAttribute('data-ai-hidden-local'));
        clone.querySelectorAll('[data-editor-hidden="false"]').forEach(el => el.removeAttribute('data-editor-hidden'));
        return clone;
    }

    function getPageContext(section) {
        const sections = getEditableSections();
        const index = sections.indexOf(section);
        return sections
            .slice(Math.max(0, index - 2), Math.min(sections.length, index + 3))
            .map(el => {
                const label = getSectionLabel(el);
                const text = el.textContent.trim().replace(/\s+/g, ' ').slice(0, 900);
                return `${label}\n${text}`;
            })
            .join('\n\n---\n\n');
    }

    function removeInlinePanel() {
        if (inlinePanel && inlinePanel.parentNode) inlinePanel.remove();
        inlinePanel = null;
    }

    function removeImagePanel() {
        if (imagePanel && imagePanel.parentNode) imagePanel.remove();
        imagePanel = null;
        activeImage = null;
    }

    function clearSelection() {
        clearLoader();
        removeInlinePanel();
        removeImagePanel();
        if (activeSection) activeSection.classList.remove('ai-section-selected');
        activeSection = null;
    }

    function removeAddControls() {
        if (addControls && addControls.parentNode) addControls.remove();
        addControls = null;
        hoveredSection = null;
    }

    function showAddControls(section) {
        if (!isEditing || !section || isRegenerating || pendingPreview) return;
        if (hoveredSection === section && addControls && addControls.isConnected) return;
        removeAddControls();
        hoveredSection = section;
        ensurePositioned(section);
        const top = document.createElement('div');
        top.className = 'ai-add-control-wrap top';
        top.innerHTML = '<button class="ai-add-section-btn" type="button" data-ai-add-position="before">+ Add section above</button>';
        const bottom = document.createElement('div');
        bottom.className = 'ai-add-control-wrap bottom';
        bottom.innerHTML = '<button class="ai-add-section-btn" type="button" data-ai-add-position="after">+ Add section below</button>';
        addControls = document.createElement('div');
        addControls.className = 'ai-add-controls';
        addControls.appendChild(top);
        addControls.appendChild(bottom);
        addControls.addEventListener('click', (e) => {
            const button = e.target.closest('[data-ai-add-position]');
            if (!button) return;
            e.preventDefault();
            e.stopPropagation();
            openAddSectionPanel(section, button.dataset.aiAddPosition);
        });
        section.appendChild(addControls);
    }

    function handleSectionHover(e) {
        if (!isEditing || isEditorElement(e.target)) return;
        const section = getEditableSectionFromTarget(e.target);
        if (section) showAddControls(section);
    }

    function buildSectionManager() {
        const list = sectionManager.querySelector('[data-ai-section-list]');
        const sections = getManageableSections();
        list.innerHTML = sections.map(section => {
            const id = section.getAttribute('id') || '';
            const hidden = isSectionHidden(section);
            return `
                <div class="ai-section-row" data-ai-manager-row="${escapeHtml(id)}">
                    <div class="ai-section-row-label ${hidden ? 'is-hidden' : ''}" title="${escapeHtml(getSectionLabel(section))}">
                        ${escapeHtml(getSectionLabel(section))}
                    </div>
                    <button class="ai-inline-btn" type="button" data-ai-toggle-section="${escapeHtml(id)}">${hidden ? 'Show' : 'Hide'}</button>
                </div>
            `;
        }).join('') || '<div class="ai-inline-message">No sections found.</div>';
    }

    function isSectionHidden(section) {
        if (!section) return false;
        const computed = window.getComputedStyle(section);
        return section.dataset.editorHidden === 'true' || section.dataset.aiHiddenLocal === 'true' || computed.display === 'none' || section.hidden;
    }

    function ensureHiddenPlaceholder(section) {
        const sectionId = section.getAttribute('id');
        if (!sectionId || document.querySelector(`.ai-hidden-section-placeholder[data-section-id="${escapeCssIdent(sectionId)}"]`)) return;
        const placeholder = document.createElement('div');
        placeholder.className = 'ai-hidden-section-placeholder';
        placeholder.dataset.sectionId = sectionId;
        placeholder.innerHTML = `
            Hidden section: ${escapeHtml(getSectionLabel(section))}
            <button class="ai-inline-btn" type="button" data-ai-show-hidden="${escapeHtml(sectionId)}" style="margin-left:10px;">Show</button>
        `;
        section.before(placeholder);
    }

    function removeHiddenPlaceholder(sectionId) {
        document.querySelectorAll(`.ai-hidden-section-placeholder[data-section-id="${escapeCssIdent(sectionId)}"]`).forEach(el => el.remove());
    }

    function setSectionHidden(section, hidden) {
        if (!section || pendingPreview || isRegenerating) return;
        const sectionId = section.getAttribute('id');
        if (!sectionId) {
            alert('This section needs an id before it can be hidden safely.');
            return;
        }
        if (hidden) {
            if (activeSection === section) clearSelection();
            section.dataset.aiHiddenLocal = 'true';
            section.dataset.editorHidden = 'true';
            section.style.display = 'none';
            ensureHiddenPlaceholder(section);
        } else {
            section.dataset.aiHiddenLocal = 'false';
            section.dataset.editorHidden = 'false';
            section.style.display = '';
            section.hidden = false;
            removeHiddenPlaceholder(sectionId);
            hydrateReplacementSection(section);
        }
        markVisibilityDirty(section, hidden);
        buildSectionManager();
    }

    sectionManager.addEventListener('click', (e) => {
        const button = e.target.closest('[data-ai-toggle-section]');
        if (!button) return;
        const sectionId = button.dataset.aiToggleSection;
        const section = getManageableSections().find(item => item.getAttribute('id') === sectionId);
        if (section) setSectionHidden(section, !isSectionHidden(section));
    });

    document.addEventListener('click', (e) => {
        const button = e.target.closest('[data-ai-show-hidden]');
        if (!button) return;
        e.preventDefault();
        e.stopPropagation();
        const section = getManageableSections().find(item => item.getAttribute('id') === button.dataset.aiShowHidden);
        if (section) setSectionHidden(section, false);
    }, true);

    function openAddSectionPanel(anchorSection, position) {
        if (!anchorSection || isRegenerating) return;
        if (pendingPreview) {
            setPanelMessage('Accept or revert the current preview before adding another section.', 'error');
            return;
        }
        removeInlinePanel();
        removeImagePanel();
        removeAddControls();
        if (activeSection && activeSection !== anchorSection) activeSection.classList.remove('ai-section-selected');
        activeSection = anchorSection;
        ensurePositioned(anchorSection);
        activeSection.classList.add('ai-section-selected');
        inlinePanel = document.createElement('div');
        inlinePanel.className = 'ai-inline-panel';
        inlinePanel.dataset.placement = position === 'before' ? 'before' : 'inside';
        inlinePanel.innerHTML = `
            <div class="ai-inline-title">
                <div>
                    <span class="ai-inline-kicker">Add section ${position === 'before' ? 'above' : 'below'}</span>
                    <div class="ai-inline-section">${escapeHtml(getSectionLabel(anchorSection))}</div>
                </div>
                <button class="ai-inline-close" type="button" title="Close">&times;</button>
            </div>
            <textarea id="ai-new-section-instruction" placeholder="Describe the new section to generate. Example: add a compact testimonial section with 3 client quotes matching this page style."></textarea>
            <div class="ai-inline-actions">
                <button class="ai-inline-btn primary" type="button" data-ai-action="generate-new-section">Generate Section</button>
                <button class="ai-inline-btn" type="button" data-ai-action="cancel">Cancel</button>
            </div>
            <div class="ai-inline-message"></div>
        `;
        inlinePanel.querySelector('.ai-inline-close').addEventListener('click', closePanel);
        inlinePanel.querySelector('[data-ai-action="cancel"]').addEventListener('click', closePanel);
        inlinePanel.querySelector('[data-ai-action="generate-new-section"]').addEventListener('click', () => generateNewSection(anchorSection, position));
        anchorSection.appendChild(inlinePanel);
        inlinePanel.querySelector('textarea').focus();
    }

    function buildPromptPanel(section) {
        removeInlinePanel();
        const sectionImages = Array.from(section.querySelectorAll('img')).filter(img => !img.closest('.ai-inline-panel'));
        const imageTools = sectionImages.length ? `
            <label style="display:block;margin:10px 0 6px;color:rgba(255,255,255,.55);font-size:10px;font-weight:800;letter-spacing:.12em;text-transform:uppercase;">Images in this section</label>
            <div class="ai-inline-actions" style="margin-top:0;">
                <select data-ai-section-image-select style="flex:1;min-width:0;border-radius:999px;border:1px solid rgba(255,255,255,.16);background:rgba(255,255,255,.08);color:white;padding:8px 10px;font:12px system-ui;">
                    ${sectionImages.map((img, index) => `<option value="${index}">${escapeHtml((img.getAttribute('alt') || img.getAttribute('src') || `Image ${index + 1}`).slice(0, 70))}</option>`).join('')}
                </select>
                <button class="ai-inline-btn" type="button" data-ai-action="edit-image">Edit Image</button>
            </div>
        ` : '';
        inlinePanel = document.createElement('div');
        inlinePanel.className = 'ai-inline-panel';
        inlinePanel.innerHTML = `
            <div class="ai-inline-title">
                <div>
                    <span class="ai-inline-kicker">Selected section</span>
                    <div class="ai-inline-section">${escapeHtml(getSectionLabel(section))}</div>
                </div>
                <button class="ai-inline-close" type="button" title="Close">&times;</button>
            </div>
            ${imageTools}
            <textarea id="ai-section-instruction" placeholder="Tell the agent what to change in this section only."></textarea>
            <div class="ai-inline-actions">
                <button class="ai-inline-btn primary" type="button" data-ai-action="regenerate">Regenerate</button>
                <button class="ai-inline-btn" type="button" data-ai-action="cancel">Cancel</button>
            </div>
            <div class="ai-inline-message"></div>
        `;
        inlinePanel.querySelector('.ai-inline-close').addEventListener('click', closePanel);
        inlinePanel.querySelector('[data-ai-action="cancel"]').addEventListener('click', closePanel);
        inlinePanel.querySelector('[data-ai-action="regenerate"]').addEventListener('click', regenerateActiveSection);
        const editImageBtn = inlinePanel.querySelector('[data-ai-action="edit-image"]');
        if (editImageBtn) {
            editImageBtn.addEventListener('click', () => {
                const select = inlinePanel.querySelector('[data-ai-section-image-select]');
                const img = sectionImages[Number(select.value || 0)];
                if (img) openImagePanel(img);
            });
        }
        section.appendChild(inlinePanel);

        if (inlinePanel.getBoundingClientRect().top < 72) {
            inlinePanel.dataset.placement = 'inside';
        }
        inlinePanel.querySelector('textarea').focus();
    }

    function buildPreviewPanel(section) {
        removeInlinePanel();
        inlinePanel = document.createElement('div');
        inlinePanel.className = 'ai-inline-panel';
        inlinePanel.innerHTML = `
            <div class="ai-inline-title">
                <div>
                    <span class="ai-inline-kicker">Preview ready</span>
                    <div class="ai-inline-section">${escapeHtml(getSectionLabel(section))}</div>
                </div>
            </div>
            <div class="ai-inline-actions">
                <button class="ai-inline-btn primary" type="button" data-ai-action="accept">Accept</button>
                <button class="ai-inline-btn danger" type="button" data-ai-action="revert">Revert</button>
            </div>
            <div class="ai-inline-message success">Preview ready. Accept to keep it, or revert to restore the original section.</div>
        `;
        inlinePanel.querySelector('[data-ai-action="accept"]').addEventListener('click', acceptPreview);
        inlinePanel.querySelector('[data-ai-action="revert"]').addEventListener('click', revertPreview);
        section.appendChild(inlinePanel);
    }

    function escapeHtml(value) {
        return String(value || '')
            .replace(/&/g, '&amp;')
            .replace(/</g, '&lt;')
            .replace(/>/g, '&gt;')
            .replace(/"/g, '&quot;')
            .replace(/'/g, '&#039;');
    }

    function escapeCssIdent(value) {
        if (window.CSS && CSS.escape) return CSS.escape(value);
        return String(value || '').replace(/[^a-zA-Z0-9_-]/g, '\\$&');
    }

    function apiUrl(path) {
        return `${apiOrigin}${path}`;
    }

    function networkErrorMessage(error) {
        if (error && /failed to fetch/i.test(error.message || '')) {
            return 'Failed to reach the local editor server. Open this page through http://127.0.0.1:5001 or start the Flask server with python3 server.py.';
        }
        return (error && error.message) || 'Request failed.';
    }

    function closePanel() {
        if (isRegenerating) return;
        if (pendingPreview) {
            setPanelMessage('Accept or revert this preview before selecting another section.', 'error');
            return;
        }
        clearSelection();
    }

    function selectSection(section) {
        if (!isEditing || !section || isRegenerating) return;
        if (pendingPreview && section !== activeSection) {
            setPanelMessage('Accept or revert this preview before selecting another section.', 'error');
            activeSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
            return;
        }
        const previousSection = activeSection;
        if (previousSection && previousSection !== section) {
            previousSection.classList.remove('ai-section-selected');
            removeInlinePanel();
        }
        activeSection = section;
        ensurePositioned(activeSection);
        activeSection.classList.add('ai-section-selected');
        activeSection.classList.remove('ai-section-preview');
        if (!pendingPreview && (!inlinePanel || previousSection !== section)) buildPromptPanel(activeSection);
    }

    function handleSectionClick(e) {
        if (!isEditing || isEditorElement(e.target)) return;
        const editableImage = e.target.closest('img.ai-editable-img');
        if (editableImage) {
            e.preventDefault();
            e.stopPropagation();
            openImagePanel(editableImage);
            return;
        }
        const section = getEditableSectionFromTarget(e.target);
        if (!section) return;
        const isEditableText = e.target.closest('[contenteditable="true"]');
        selectSection(section);
        if (isEditableText && section === activeSection) return;
        e.preventDefault();
        e.stopPropagation();
    }

    function setupGranularEditing(enable) {
        document.querySelectorAll(textSelectors).forEach(el => {
            if (el.closest('#ai-editor-bar, .ai-modal, .ai-inline-panel')) return;
            el.contentEditable = enable;
        });

        document.querySelectorAll('img').forEach(img => {
            if (img.closest('#ai-editor-bar, .ai-modal, .ai-inline-panel')) return;
            if (enable) {
                img.classList.add('ai-editable-img');
                img.addEventListener('click', handleImageClick);
            } else {
                img.classList.remove('ai-editable-img');
                img.removeEventListener('click', handleImageClick);
            }
        });

        if (enable) {
            document.addEventListener('click', handleSectionClick, true);
            document.addEventListener('input', handleEditableInput, true);
            document.addEventListener('mousemove', handleSectionHover, true);
            sectionManager.classList.add('open');
            getManageableSections().forEach(section => {
                if (isSectionHidden(section)) ensureHiddenPlaceholder(section);
            });
            buildSectionManager();
        } else {
            document.removeEventListener('click', handleSectionClick, true);
            document.removeEventListener('input', handleEditableInput, true);
            document.removeEventListener('mousemove', handleSectionHover, true);
            sectionManager.classList.remove('open');
            removeAddControls();
            document.querySelectorAll('.ai-hidden-section-placeholder').forEach(el => el.remove());
            clearSelection();
            pendingPreview = null;
        }
    }

    function handleEditableInput(e) {
        if (!isEditing || isEditorElement(e.target) || !e.target.closest('[contenteditable="true"]')) return;
        const section = getEditableSectionFromTarget(e.target);
        markDirty(section ? 'section' : 'full', section);
    }

    function handleImageClick(e) {
        if (!isEditing || isEditorElement(e.target)) return;
        e.preventDefault();
        e.stopPropagation();
        openImagePanel(e.target);
    }

    function openImagePanel(img) {
        removeImagePanel();
        activeImage = img;
        const rect = img.getBoundingClientRect();
        imagePanel = document.createElement('div');
        imagePanel.className = 'ai-image-panel';
        imagePanel.style.top = `${Math.min(Math.max(rect.top + 12, 12), window.innerHeight - 420)}px`;
        imagePanel.style.left = `${Math.min(Math.max(rect.left + 12, 12), window.innerWidth - 400)}px`;
        imagePanel.innerHTML = `
            <div class="ai-inline-title">
                <div>
                    <span class="ai-inline-kicker">Image slot</span>
                    <div class="ai-inline-section">${escapeHtml(img.getAttribute('alt') || img.getAttribute('src') || 'Selected image')}</div>
                </div>
                <button class="ai-inline-close" type="button" data-ai-image-close>&times;</button>
            </div>
            <label>Upload from computer</label>
            <input type="file" accept="image/*" data-ai-image-upload>
            <label>Replace with URL</label>
            <input type="url" data-ai-image-url value="${escapeHtml(img.getAttribute('src') || '')}">
            <div class="ai-image-actions">
                <button class="ai-inline-btn" type="button" data-ai-image-url-apply>Use URL</button>
            </div>
            <label>Generate with ChatGPT Image</label>
            <textarea data-ai-image-prompt placeholder="Describe the exact image to generate for this slot. Example: photorealistic close-up of precision plastic injection parts on a dark industrial workbench, blue technical lighting, no text."></textarea>
            <div class="ai-image-actions">
                <button class="ai-inline-btn primary" type="button" data-ai-image-generate>Generate Image</button>
                <button class="ai-inline-btn" type="button" data-ai-image-cancel>Cancel</button>
            </div>
            <div class="ai-inline-message"></div>
        `;
        document.body.appendChild(imagePanel);
        imagePanel.querySelector('[data-ai-image-close]').addEventListener('click', removeImagePanel);
        imagePanel.querySelector('[data-ai-image-cancel]').addEventListener('click', removeImagePanel);
        imagePanel.querySelector('[data-ai-image-url-apply]').addEventListener('click', applyImageUrl);
        imagePanel.querySelector('[data-ai-image-upload]').addEventListener('change', uploadSelectedImage);
        imagePanel.querySelector('[data-ai-image-generate]').addEventListener('click', generateImageForSlot);
    }

    function setImageMessage(message, kind) {
        if (!imagePanel) return;
        const node = imagePanel.querySelector('.ai-inline-message');
        node.textContent = message || '';
        node.classList.remove('error', 'success');
        if (kind) node.classList.add(kind);
    }

    function setImageBusy(isBusy) {
        if (!imagePanel) return;
        imagePanel.querySelectorAll('button, input, textarea').forEach(el => { el.disabled = isBusy; });
    }

    function setImageSrc(url) {
        if (!activeImage || !url) return;
        activeImage.setAttribute('src', url);
        if (activeImage.srcset) activeImage.removeAttribute('srcset');
        const section = getEditableSectionFromTarget(activeImage);
        markDirty(section ? 'section' : 'full', section);
    }

    function applyImageUrl() {
        const input = imagePanel ? imagePanel.querySelector('[data-ai-image-url]') : null;
        const url = input ? input.value.trim() : '';
        if (!url) {
            setImageMessage('Add an image URL first.', 'error');
            return;
        }
        setImageSrc(url);
        setImageMessage('Image URL applied. Save changes when ready.', 'success');
    }

    async function uploadSelectedImage(e) {
        const file = e.target.files && e.target.files[0];
        if (!file) return;
        const formData = new FormData();
        formData.append('image', file);
        setImageBusy(true);
        setImageMessage('Uploading image...');
        try {
            const response = await fetch(apiUrl('/api/upload_image'), { method: 'POST', body: formData });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || 'Image upload failed');
            setImageSrc(result.image_url);
            setImageMessage('Image uploaded and applied. Save changes when ready.', 'success');
        } catch (error) {
            console.error(error);
            setImageMessage(networkErrorMessage(error), 'error');
        } finally {
            setImageBusy(false);
        }
    }

    async function generateImageForSlot() {
        const promptEl = imagePanel ? imagePanel.querySelector('[data-ai-image-prompt]') : null;
        const prompt = promptEl ? promptEl.value.trim() : '';
        if (!prompt) {
            setImageMessage('Add a prompt for ChatGPT Image first.', 'error');
            return;
        }
        setImageBusy(true);
        setImageMessage('Generating image with ChatGPT Image...');
        try {
            const response = await fetch(apiUrl('/api/generate_image'), {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt })
            });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || 'Image generation failed');
            setImageSrc(result.image_url);
            setImageMessage('Generated image applied. Save changes when ready.', 'success');
        } catch (error) {
            console.error(error);
            setImageMessage(networkErrorMessage(error), 'error');
        } finally {
            setImageBusy(false);
        }
    }

    function enableEditingForSection(section) {
        section.querySelectorAll(textSelectors).forEach(el => {
            if (!el.closest('.ai-inline-panel')) el.contentEditable = true;
        });
        section.querySelectorAll('img').forEach(img => {
            if (img.closest('.ai-inline-panel')) return;
            img.classList.add('ai-editable-img');
            img.addEventListener('click', handleImageClick);
        });
    }

    function hydrateReplacementSection(section) {
        if (isEditing) enableEditingForSection(section);
        section.querySelectorAll('.reveal, .motion-fade, .motion-scale, .motion-split > *').forEach(el => {
            el.style.opacity = '1';
            el.style.transform = 'none';
            el.classList.add('active');
        });
        if (!window.gsap) return;
        section.querySelectorAll('.tilt-card').forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const px = (e.clientX - rect.left) / rect.width - 0.5;
                const py = (e.clientY - rect.top) / rect.height - 0.5;
                window.gsap.to(card, { rotateY: px * 7, rotateX: py * -7, y: -3, duration: 0.35, ease: 'power2.out' });
            });
            card.addEventListener('mouseleave', () => {
                window.gsap.to(card, { rotateY: 0, rotateX: 0, y: 0, duration: 0.45, ease: 'power3.out' });
            });
        });
        section.querySelectorAll('.magnetic').forEach(el => {
            el.addEventListener('mousemove', (e) => {
                const rect = el.getBoundingClientRect();
                const x = (e.clientX - rect.left - rect.width / 2) * 0.18;
                const y = (e.clientY - rect.top - rect.height / 2) * 0.18;
                window.gsap.to(el, { x, y, duration: 0.3, ease: 'power3.out' });
            });
            el.addEventListener('mouseleave', () => {
                window.gsap.to(el, { x: 0, y: 0, duration: 0.45, ease: 'elastic.out(1, .45)' });
            });
        });
    }

    async function generateNewSection(anchorSection, position) {
        if (!anchorSection || isRegenerating || pendingPreview) return;
        const instructionEl = inlinePanel ? inlinePanel.querySelector('textarea') : null;
        const instruction = instructionEl ? instructionEl.value.trim() : '';
        if (!instruction) {
            setPanelMessage('Add an instruction for the new section first.', 'error');
            if (instructionEl) instructionEl.focus();
            return;
        }
        if (!anchorSection.getAttribute('id')) {
            setPanelMessage('This anchor section needs an id before a new section can be inserted safely.', 'error');
            return;
        }

        const filename = window.location.pathname.split('/').pop() || 'index.html';
        const cleanAnchor = cloneWithoutEditorArtifacts(anchorSection);
        isRegenerating = true;
        setRegenerateDisabled(true);
        setPanelMessage('Analyzing request...');
        setLoader(anchorSection, 'Analyzing request...');

        const payload = {
            filename,
            anchor_section_id: anchorSection.getAttribute('id') || '',
            position,
            anchor_section_html: cleanAnchor.outerHTML,
            instruction,
            page_title: document.title || '',
            page_context: getPageContext(anchorSection)
        };

        try {
            await new Promise(resolve => setTimeout(resolve, 150));
            setPanelMessage('Generating new section...');
            if (loader) loader.querySelector('span:last-child').textContent = 'Generating new section...';

            const response = await fetch(apiUrl('/api/generate_new_section'), {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            const result = await response.json();
            if (!response.ok) throw new Error(result.error || 'New section generation failed');

            const wrapper = document.createElement('div');
            wrapper.innerHTML = String(result.section_html || '').trim();
            const generated = wrapper.querySelector('section');
            if (!generated) throw new Error('The response did not include a section element.');

            clearLoader();
            removeInlinePanel();
            if (position === 'before') {
                anchorSection.before(generated);
            } else {
                anchorSection.after(generated);
            }
            activeSection = generated;
            pendingPreview = {
                type: 'insert',
                anchorSectionId: anchorSection.getAttribute('id') || '',
                position,
                sectionId: result.section_id || generated.getAttribute('id') || ''
            };
            ensurePositioned(activeSection);
            hydrateReplacementSection(activeSection);
            activeSection.classList.add('ai-section-selected', 'ai-section-preview');
            buildPreviewPanel(activeSection);
            buildSectionManager();
            activeSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
            statusLabel.textContent = 'Preview Ready';
        } catch (e) {
            console.error(e);
            clearLoader();
            setPanelMessage(networkErrorMessage(e), 'error');
            statusLabel.textContent = 'Failed, Try Again';
        } finally {
            isRegenerating = false;
            setRegenerateDisabled(false);
        }
    }

    async function regenerateActiveSection() {
        if (!activeSection || isRegenerating || pendingPreview) return;
        const instructionEl = inlinePanel ? inlinePanel.querySelector('textarea') : null;
        const instruction = instructionEl ? instructionEl.value.trim() : '';
        if (!instruction) {
            setPanelMessage('Add an instruction for this section first.', 'error');
            if (instructionEl) instructionEl.focus();
            return;
        }

        const originalSection = activeSection;
        const originalHTML = cloneWithoutEditorArtifacts(originalSection).outerHTML;
        const cleanSection = cloneWithoutEditorArtifacts(originalSection);
        const filename = window.location.pathname.split('/').pop() || 'index.html';

        isRegenerating = true;
        setRegenerateDisabled(true);
        setPanelMessage('Analyzing request...');
        setLoader(originalSection, 'Analyzing request...');

        const payload = {
            filename,
            section_id: originalSection.getAttribute('id') || '',
            section_html: cleanSection.outerHTML,
            instruction,
            page_title: document.title || '',
            page_context: getPageContext(originalSection)
        };

        try {
            await new Promise(resolve => setTimeout(resolve, 150));
            setPanelMessage('Regenerating section...');
            if (loader) loader.querySelector('span:last-child').textContent = 'Regenerating section...';

            const response = await fetch(apiUrl('/api/regenerate_section'), {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            const result = await response.json();
            if (!response.ok) {
                throw new Error(result.error || 'Section regeneration failed');
            }

            const wrapper = document.createElement('div');
            wrapper.innerHTML = String(result.section_html || '').trim();
            const replacement = wrapper.querySelector('section');
            if (!replacement) throw new Error('The response did not include a section element.');

            clearLoader();
            removeInlinePanel();
            originalSection.replaceWith(replacement);
            activeSection = replacement;
            pendingPreview = { type: 'replace', originalHTML };
            ensurePositioned(activeSection);
            hydrateReplacementSection(activeSection);
            activeSection.classList.add('ai-section-selected', 'ai-section-preview');
            buildPreviewPanel(activeSection);
            activeSection.scrollIntoView({ behavior: 'smooth', block: 'center' });
            statusLabel.textContent = 'Preview Ready';
        } catch (e) {
            console.error(e);
            clearLoader();
            setPanelMessage(networkErrorMessage(e), 'error');
            statusLabel.textContent = 'Failed, Try Again';
        } finally {
            isRegenerating = false;
            setRegenerateDisabled(false);
        }
    }

    function acceptPreview() {
        if (!activeSection || !pendingPreview) return;
        activeSection.classList.remove('ai-section-preview');
        if (pendingPreview.type === 'insert') {
            markInsertionDirty({
                filename: window.location.pathname.split('/').pop() || 'index.html',
                anchor_section_id: pendingPreview.anchorSectionId,
                position: pendingPreview.position,
                section_id: pendingPreview.sectionId || activeSection.getAttribute('id') || '',
                section_html: cloneWithoutEditorArtifacts(activeSection).outerHTML
            });
        } else {
            markDirty('section', activeSection);
        }
        pendingPreview = null;
        statusLabel.textContent = 'Edit Mode On';
        setPanelMessage('Accepted. Click Save Changes to write the file.', 'success');
        buildPromptPanel(activeSection);
        buildSectionManager();
    }

    function revertPreview() {
        if (!activeSection || !pendingPreview) return;
        if (pendingPreview.type === 'insert') {
            const nextSection = getManageableSections().find(section => section.getAttribute('id') === pendingPreview.anchorSectionId) || null;
            removeInlinePanel();
            activeSection.remove();
            activeSection = nextSection;
            pendingPreview = null;
            if (activeSection) {
                activeSection.classList.add('ai-section-selected');
                buildPromptPanel(activeSection);
            }
            buildSectionManager();
            statusLabel.textContent = 'Edit Mode On';
            return;
        }
        const wrapper = document.createElement('div');
        wrapper.innerHTML = pendingPreview.originalHTML;
        const original = wrapper.querySelector('section, header, footer');
        if (!original) return;
        removeInlinePanel();
        activeSection.replaceWith(original);
        activeSection = original;
        pendingPreview = null;
        ensurePositioned(activeSection);
        hydrateReplacementSection(activeSection);
        activeSection.classList.add('ai-section-selected');
        buildPromptPanel(activeSection);
        statusLabel.textContent = 'Edit Mode On';
    }

    themeBtn.onclick = () => {
        modalOverlay.classList.add('open');
        modal.classList.add('open');
    };

    modal.querySelector('.ai-modal-close').onclick = closeThemeModal;
    modalOverlay.onclick = closeThemeModal;

    function closeThemeModal() {
        modalOverlay.classList.remove('open');
        modal.classList.remove('open');
    }

    modal.querySelector('#ai-apply-theme').onclick = () => {
        const headingFont = document.getElementById('ai-font-heading').value.trim();
        const bodyFont = document.getElementById('ai-font-body').value.trim();
        const customCss = document.getElementById('ai-custom-css').value.trim();
        let css = '';

        if (headingFont || bodyFont) {
            const fonts = [];
            if (headingFont) fonts.push(headingFont.replace(/ /g, '+'));
            if (bodyFont) fonts.push(bodyFont.replace(/ /g, '+'));
            css += `@import url('https://fonts.googleapis.com/css2?family=${fonts.join('&family=')}&display=swap');\n`;
        }
        if (headingFont) {
            css += `h1, h2, h3, h4, h5, h6, .font-display, .font-serif { font-family: '${headingFont}', serif !important; }\n`;
        }
        if (bodyFont) {
            css += `p, span, a, li, button, .font-body, .font-sans, .font-accent { font-family: '${bodyFont}', sans-serif !important; }\n`;
        }
        if (customCss) css += customCss + '\n';

        themeOverrides.innerHTML = css;
        closeThemeModal();
        markDirty('full');
    };

    toggleBtn.onclick = () => {
        if (isRegenerating) return;
        if (isEditing && pendingPreview) {
            statusLabel.textContent = 'Accept Or Revert Preview';
            return;
        }
        isEditing = !isEditing;
        toggleBtn.innerText = isEditing ? 'Stop Editing' : 'Start Editing';
        statusLabel.textContent = isEditing ? 'Edit Mode On' : 'Edit Mode Off';
        saveBtn.style.display = (isEditing || hasUnsavedChanges) ? 'block' : 'none';
        setupGranularEditing(isEditing);
    };

    saveBtn.onclick = async () => {
        if (pendingPreview) {
            statusLabel.textContent = 'Accept Or Revert Preview';
            return;
        }

        const originalText = saveBtn.innerText;
        saveBtn.innerText = 'Saving...';
        saveBtn.disabled = true;

        const wasEditing = isEditing;
        let didFullDomSave = false;
        try {
            if (!requiresFullDomSave && (dirtySections.size > 0 || dirtyInsertions.length > 0 || visibilityChanges.size > 0)) {
                for (const sectionPayload of dirtySections.values()) {
                    const response = await fetch(apiUrl('/api/save_section'), {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(sectionPayload)
                    });
                    if (!response.ok) {
                        const err = await response.json().catch(() => ({}));
                        throw new Error(err.error || `Error saving section ${sectionPayload.section_id}`);
                    }
                }
                for (const insertionPayload of dirtyInsertions) {
                    const response = await fetch(apiUrl('/api/insert_section'), {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(insertionPayload)
                    });
                    if (!response.ok) {
                        const err = await response.json().catch(() => ({}));
                        throw new Error(err.error || `Error inserting section ${insertionPayload.section_id}`);
                    }
                }
                for (const visibilityPayload of visibilityChanges.values()) {
                    const response = await fetch(apiUrl('/api/set_section_visibility'), {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify(visibilityPayload)
                    });
                    if (!response.ok) {
                        const err = await response.json().catch(() => ({}));
                        throw new Error(err.error || `Error updating section ${visibilityPayload.section_id}`);
                    }
                }
            } else {
                didFullDomSave = true;
                if (wasEditing) setupGranularEditing(false);

                const clone = document.documentElement.cloneNode(true);
                clone.querySelectorAll('#ai-editor-bar, #ai-editor-styles, .ai-modal-overlay, .ai-modal, .ai-inline-panel, .ai-image-panel, .ai-section-loader, .ai-add-controls, .ai-add-control-wrap, .ai-section-manager, .ai-hidden-section-placeholder').forEach(el => el.remove());
                clone.querySelectorAll('.ai-section-selected, .ai-section-preview, .ai-section-busy').forEach(el => {
                    el.classList.remove('ai-section-selected', 'ai-section-preview', 'ai-section-busy');
                });
                clone.querySelectorAll('.ai-editable-img').forEach(el => el.classList.remove('ai-editable-img'));
                clone.querySelectorAll('[contenteditable]').forEach(el => el.removeAttribute('contenteditable'));
                clone.querySelectorAll('[data-ai-hidden-local]').forEach(el => el.removeAttribute('data-ai-hidden-local'));
                clone.querySelectorAll('[data-editor-hidden="false"]').forEach(el => el.removeAttribute('data-editor-hidden'));

                const content = '<!DOCTYPE html>\n' + clone.outerHTML;
                const filename = window.location.pathname.split('/').pop() || 'index.html';
                const response = await fetch(apiUrl('/api/save_html'), {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ filename, content })
                });
                if (!response.ok) throw new Error('Error saving file');
            }

            hasUnsavedChanges = false;
            requiresFullDomSave = false;
            dirtySections.clear();
            dirtyInsertions.length = 0;
            visibilityChanges.clear();
            buildSectionManager();
            saveBtn.innerText = 'Saved!';
            statusLabel.textContent = 'Saved';
            setTimeout(() => {
                saveBtn.innerText = originalText;
                saveBtn.disabled = false;
                statusLabel.textContent = wasEditing ? 'Edit Mode On' : 'Edit Mode Off';
            }, 1600);
        } catch (e) {
            console.error(e);
            alert(networkErrorMessage(e));
            saveBtn.innerText = 'Error';
            saveBtn.disabled = false;
        }

        if (wasEditing && didFullDomSave) {
            isEditing = true;
            setupGranularEditing(true);
        }
    };
})();
