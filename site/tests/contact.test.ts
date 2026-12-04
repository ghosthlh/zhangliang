import assert from 'node:assert/strict';
import test from 'node:test';
import { messages } from '../src/i18n/messages.ts';
import {
  buildContactDrillScript,
  contactDrillMarkup,
  invalidFields,
  normalizedDraft,
  parseContactType,
  type ContactDraft,
  type ContactDrillScriptCopy,
} from '../src/site/contact.ts';

const empty: ContactDraft = {
  type: '',
  name: '',
  reading: '',
  email: '',
  phone: '',
  company: '',
  message: '',
  demoRead: false,
};

function filled(overrides: Partial<ContactDraft> = {}): ContactDraft {
  return {
    type: 'franchise',
    name: '架空の顧客',
    reading: 'かくうのこきゃく',
    email: 'demo@example.invalid',
    phone: '000-0000-0000',
    company: '',
    message: '架空の確認用です。送信しません。',
    demoRead: true,
    ...overrides,
  };
}

test('联系类型只接受四种值，查询里的其他值没有预选', () => {
  assert.equal(parseContactType('franchise'), 'franchise');
  assert.equal(parseContactType('store-product'), 'store-product');
  assert.equal(parseContactType('property'), 'property');
  assert.equal(parseContactType('media-other'), 'media-other');
  assert.equal(parseContactType('not-a-type'), undefined);
  assert.equal(parseContactType('Franchise'), undefined);
  assert.equal(parseContactType('done'), undefined);
  assert.equal(parseContactType(''), undefined);
  assert.equal(parseContactType(null), undefined);
  assert.equal(parseContactType(undefined), undefined);
});

test('演练必填和邮箱格式在本地判断，公司可空', () => {
  assert.deepEqual(invalidFields(empty), ['type', 'name', 'reading', 'email', 'phone', 'message', 'demoRead']);
  assert.deepEqual(invalidFields(filled({ email: 'not-an-email' })), ['email']);
  assert.deepEqual(invalidFields(filled({ email: 'demo@example' })), ['email']);
  assert.deepEqual(invalidFields(filled({ type: 'nope' })), ['type']);
  assert.deepEqual(invalidFields(filled({ phone: '   ' })), ['phone']);
  assert.deepEqual(invalidFields(filled({ demoRead: false })), ['demoRead']);
  assert.deepEqual(invalidFields(filled()), []);
  assert.equal(normalizedDraft(filled({ company: '  架空の会社  ', name: ' 架空の顧客 ' })).company, '架空の会社');
  assert.equal(normalizedDraft(filled({ name: ' 架空の顧客 ' })).name, '架空の顧客');
});

test('演练脚本只读取类型参数，不包含传输或存储', () => {
  const copy: ContactDrillScriptCopy = {
    errors: messages.ja.contactDrill.errors,
    samples: messages.ja.contactDrill.samples,
    labels: {
      type: messages.ja.contactDrill.typeLabel,
      name: messages.ja.contactDrill.nameLabel,
      reading: messages.ja.contactDrill.readingLabel,
      email: messages.ja.contactDrill.emailLabel,
      phone: messages.ja.contactDrill.phoneLabel,
      company: messages.ja.contactDrill.companyLabel,
      message: messages.ja.contactDrill.messageLabel,
      demoRead: messages.ja.contactDrill.demoShort,
    },
    types: messages.ja.contactDrill.types,
    companyEmpty: messages.ja.contactDrill.companyEmpty,
    demoYes: messages.ja.contactDrill.demoYes,
    done: messages.ja.contactDrill.done,
  };
  const script = buildContactDrillScript(copy);
  assert.equal(contactDrillMarkup(script).startsWith('<script>'), true);
  assert.equal(script.includes('演练已完成，内容未发送'), false);
  assert.equal(script.includes('演習は完了しました。内容は送信していません。'), true);
  assert.equal(script.includes("get('type')") || script.includes('get("type")'), true);
  assert.equal(script.includes('step'), true);
  assert.equal(script.includes("get('step')") || script.includes('get("step")'), false);
  for (const token of [
    'fetch(',
    'XMLHttpRequest',
    'WebSocket',
    'sendBeacon',
    'localStorage',
    'sessionStorage',
    'indexedDB',
    'document.cookie',
    'pushState',
    'replaceState',
    'location.assign',
    'location.replace',
    'location.href',
    'innerHTML',
    'document.write',
    'eval(',
    'new Function',
    'mailto:',
  ]) {
    assert.equal(script.includes(token), false, token);
  }
  assert.throws(() => contactDrillMarkup(`${script}</script>`));
});
