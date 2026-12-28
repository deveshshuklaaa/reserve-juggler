import { money } from '../utils/format';
import { parseRupees } from '../utils/funding';
import { Field } from './ui';

function hint(value, empty) {
  try { const paise = parseRupees(value, ''); return paise === 0 ? empty : money(paise, true); }
  catch { return 'Enter an amount in rupees.'; }
}

export default function FundingFields({ value, onChange, disabled, cashRef }) {
  return <>
    <Field label="Opening cash (₹)" hint={hint(value.cash, 'No opening cash')}><input ref={cashRef} type="text" inputMode="decimal" autoComplete="off" required disabled={disabled} value={value.cash} onChange={(event) => onChange({ ...value, cash: event.target.value })} /></Field>
    <Field label="Overdraft limit (₹)" hint={hint(value.overdraft, 'No overdraft')}><input type="text" inputMode="decimal" autoComplete="off" required disabled={disabled} value={value.overdraft} onChange={(event) => onChange({ ...value, overdraft: event.target.value })} /></Field>
  </>;
}
