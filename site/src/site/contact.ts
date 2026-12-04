export const CONTACT_TYPES = ['store-product', 'franchise', 'property', 'media-other'] as const;
export type ContactType = (typeof CONTACT_TYPES)[number];
export type ContactField = 'type' | 'name' | 'reading' | 'email' | 'phone' | 'message' | 'demoRead';

export interface ContactDraft {
  type: string;
  name: string;
  reading: string;
  email: string;
  phone: string;
  company: string;
  message: string;
  demoRead: boolean;
}

export interface ContactDrillScriptCopy {
  errors: Record<ContactField, string>;
  samples: {
    name: string;
    reading: string;
    email: string;
    phone: string;
    company: string;
    message: string;
  };
  labels: Record<'type' | 'name' | 'reading' | 'email' | 'phone' | 'company' | 'message' | 'demoRead', string>;
  types: Record<ContactType, string>;
  companyEmpty: string;
  demoYes: string;
  done: string;
}

const LOGIC = `
const CONTACT_TYPES = ['store-product', 'franchise', 'property', 'media-other'];
function parseContactType(value) {
  if (typeof value !== 'string') return undefined;
  return CONTACT_TYPES.includes(value) ? value : undefined;
}
function invalidFields(draft) {
  const type = typeof draft.type === 'string' ? draft.type.trim() : '';
  const name = typeof draft.name === 'string' ? draft.name.trim() : '';
  const reading = typeof draft.reading === 'string' ? draft.reading.trim() : '';
  const email = typeof draft.email === 'string' ? draft.email.trim() : '';
  const phone = typeof draft.phone === 'string' ? draft.phone.trim() : '';
  const message = typeof draft.message === 'string' ? draft.message.trim() : '';
  const fields = [];
  if (!parseContactType(type)) fields.push('type');
  if (!name) fields.push('name');
  if (!reading) fields.push('reading');
  if (!email || !/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) fields.push('email');
  if (!phone) fields.push('phone');
  if (!message) fields.push('message');
  if (draft.demoRead !== true) fields.push('demoRead');
  return fields;
}
function normalizedDraft(draft) {
  return {
    type: draft.type.trim(),
    name: draft.name.trim(),
    reading: draft.reading.trim(),
    email: draft.email.trim(),
    phone: draft.phone.trim(),
    company: typeof draft.company === 'string' ? draft.company.trim() : '',
    message: draft.message.trim(),
    demoRead: draft.demoRead === true,
  };
}
`;

const api = new Function(`${LOGIC} return { parseContactType, invalidFields, normalizedDraft };`)() as {
  parseContactType: (value: unknown) => ContactType | undefined;
  invalidFields: (draft: ContactDraft) => ContactField[];
  normalizedDraft: (draft: ContactDraft) => ContactDraft;
};

export const parseContactType = api.parseContactType;
export const invalidFields = api.invalidFields;
export const normalizedDraft = api.normalizedDraft;

const DOM = `
(function () {
  function boot() {
    var mount = document.getElementById('contact-drill');
    var template = document.getElementById('contact-drill-template');
    if (!mount || !template || template.tagName !== 'TEMPLATE' || mount.getAttribute('data-ready') === '1') return;
    mount.setAttribute('data-ready', '1');
    mount.appendChild(template.content.cloneNode(true));
    mount.hidden = false;
    var edit = mount.querySelector('[data-panel="edit"]');
    var confirmPanel = mount.querySelector('[data-panel="confirm"]');
    var donePanel = mount.querySelector('[data-panel="done"]');
    var errors = mount.querySelector('[data-errors]');
    var summary = mount.querySelector('[data-summary]');
    var confirmTitle = mount.querySelector('[data-confirm-title]');
    var doneText = mount.querySelector('[data-done]');
    var typeField = mount.querySelector('[data-field="type"]');
    var nameField = mount.querySelector('[data-field="name"]');
    var readingField = mount.querySelector('[data-field="reading"]');
    var emailField = mount.querySelector('[data-field="email"]');
    var phoneField = mount.querySelector('[data-field="phone"]');
    var companyField = mount.querySelector('[data-field="company"]');
    var messageField = mount.querySelector('[data-field="message"]');
    var demoField = mount.querySelector('[data-field="demoRead"]');
    if (!edit || !confirmPanel || !donePanel || !errors || !summary || !confirmTitle || !doneText) return;
    if (!typeField || !nameField || !readingField || !emailField || !phoneField || !companyField || !messageField || !demoField) return;
    var step = 'edit';
    var draft = null;
    var requested = parseContactType(new URLSearchParams(window.location.search).get('type'));
    if (requested) typeField.value = requested;
    function show(next) {
      step = next;
      edit.hidden = next !== 'edit';
      confirmPanel.hidden = next !== 'confirm';
      donePanel.hidden = next !== 'done';
    }
    function readDraft() {
      return {
        type: typeField.value,
        name: nameField.value,
        reading: readingField.value,
        email: emailField.value,
        phone: phoneField.value,
        company: companyField.value,
        message: messageField.value,
        demoRead: demoField.checked,
      };
    }
    function writeErrors(fields) {
      errors.replaceChildren();
      for (var i = 0; i < fields.length; i += 1) {
        var item = document.createElement('li');
        item.textContent = copy.errors[fields[i]];
        errors.appendChild(item);
      }
      if (fields.length) errors.removeAttribute('hidden');
      else errors.setAttribute('hidden', '');
    }
    function renderSummary(value) {
      summary.replaceChildren();
      var rows = [
        ['type', copy.types[value.type] || ''],
        ['name', value.name],
        ['reading', value.reading],
        ['email', value.email],
        ['phone', value.phone],
        ['company', value.company || copy.companyEmpty],
        ['message', value.message],
        ['demoRead', copy.demoYes],
      ];
      for (var i = 0; i < rows.length; i += 1) {
        var term = document.createElement('dt');
        term.textContent = copy.labels[rows[i][0]];
        var detail = document.createElement('dd');
        detail.textContent = rows[i][1];
        summary.appendChild(term);
        summary.appendChild(detail);
      }
    }
    function clearFields() {
      var controls = edit.querySelectorAll('[data-field]');
      for (var i = 0; i < controls.length; i += 1) {
        var control = controls[i];
        if (control.type === 'checkbox') control.checked = false;
        else control.value = '';
      }
    }
    function review() {
      var problems = invalidFields(readDraft());
      writeErrors(problems);
      if (problems.length) {
        draft = null;
        show('edit');
        var first = edit.querySelector('[data-field="' + problems[0] + '"]');
        if (first && typeof first.focus === 'function') first.focus();
        return;
      }
      draft = normalizedDraft(readDraft());
      renderSummary(draft);
      show('confirm');
      confirmTitle.focus();
    }
    function finish() {
      if (step !== 'confirm' || !draft || invalidFields(draft).length) return;
      draft = null;
      clearFields();
      summary.replaceChildren();
      doneText.textContent = copy.done;
      show('done');
      doneText.focus();
    }
    function fillSample() {
      if (!parseContactType(typeField.value)) typeField.value = 'store-product';
      nameField.value = copy.samples.name;
      readingField.value = copy.samples.reading;
      emailField.value = copy.samples.email;
      phoneField.value = copy.samples.phone;
      companyField.value = copy.samples.company;
      messageField.value = copy.samples.message;
      demoField.checked = true;
    }
    mount.addEventListener('click', function (event) {
      var target = event.target;
      if (!target || !target.closest) return;
      var button = target.closest('button');
      if (!button || !mount.contains(button)) return;
      var action = button.getAttribute('data-action');
      if (action === 'sample') fillSample();
      else if (action === 'review') review();
      else if (action === 'back') {
        draft = null;
        show('edit');
        typeField.focus();
      } else if (action === 'finish') finish();
    });
    mount.addEventListener('keydown', function (event) {
      if (step !== 'edit' || event.key !== 'Enter' || event.isComposing) return;
      var target = event.target;
      if (!target || target.tagName !== 'INPUT' || target.type === 'checkbox') return;
      event.preventDefault();
      review();
    });
    show('edit');
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot, { once: true });
  else boot();
})();
`;

export function buildContactDrillScript(copy: ContactDrillScriptCopy): string {
  return `'use strict';\n${LOGIC}\nconst copy = ${JSON.stringify(copy)};\n${DOM}`;
}

export function contactDrillMarkup(script: string): string {
  const lowered = script.toLowerCase();
  if (lowered.includes('</script') || script.includes('<!--')) {
    throw new Error('演练脚本含有不能内嵌的标记');
  }
  return `<script>${script}</script>`;
}
