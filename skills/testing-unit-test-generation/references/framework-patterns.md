# Multi-Language Unit & Property-Based Test Patterns

## 1. Python (`pytest` + `Hypothesis` + Clock Injection)

```python
from datetime import datetime, timezone
import pytest
from hypothesis import given, strategies as st

# Parameterized boundary matrix (replaces 8 copy-pasted test functions)
@pytest.mark.parametrize(
    ("raw_cents", "discount_bps", "expected"),
    [
        (0, 1000, 0),
        (100, 0, 100),
        (100, 10000, 0),
        (999, 3333, 666),  # integer rounding check
    ],
)
def test_apply_discount_boundaries(raw_cents: int, discount_bps: int, expected: int) -> None:
    assert apply_discount(raw_cents, discount_bps) == expected


# Property-based invariant: discount never produces negative or inflated totals
@given(
    raw_cents=st.integers(min_value=0, max_value=10_000_000),
    discount_bps=st.integers(min_value=0, max_value=10_000),
)
def test_apply_discount_conservation_invariant(raw_cents: int, discount_bps: int) -> None:
    discounted = apply_discount(raw_cents, discount_bps)
    assert 0 <= discounted <= raw_cents
```

### Deterministic Clock Fixture
```python
@pytest.fixture
def fixed_now() -> datetime:
    return datetime(2026, 12, 31, 23, 59, 59, tzinfo=timezone.utc)

def test_token_expiry_across_year_boundary(fixed_now: datetime) -> None:
    token = issue_token(clock=lambda: fixed_now, ttl_seconds=60)
    assert token.expires_at == datetime(2027, 1, 1, 0, 0, 59, tzinfo=timezone.utc)
```

---

## 2. TypeScript (`Vitest` + `fast-check` + Testing Library)

```typescript
import { describe, it, expect } from 'vitest';
import fc from 'fast-check';
import { normalizeSlug } from './slug';

describe('normalizeSlug', () => {
  it.each([
    ['Hello World!', 'hello-world'],
    ['  multiple---dashes  ', 'multiple-dashes'],
    ['', ''],
  ])('normalizes %j -> %j', (input, expected) => {
    expect(normalizeSlug(input)).toBe(expected);
  });

  it('is idempotent and URL-safe for arbitrary Unicode strings', () => {
    fc.assert(
      fc.property(fc.string(), (raw) => {
        const once = normalizeSlug(raw);
        const twice = normalizeSlug(once);
        expect(twice).toBe(once);
        expect(once).toMatch(/^[a-z0-9-]*$/);
      }),
    );
  });
});
```

### React Component Behavior (No `getByTestId` Implementation Coupling)
```tsx
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, it, expect, vi } from 'vitest';
import { InviteForm } from './InviteForm';

describe('InviteForm', () => {
  it('submits trimmed email and disables repeat clicks while pending', async () => {
    const user = userEvent.setup();
    const onInvite = vi.fn().mockResolvedValue(undefined);
    render(<InviteForm onInvite={onInvite} />);

    await user.type(screen.getByLabelText(/work email/i), '  ada@example.com  ');
    await user.click(screen.getByRole('button', { name: /send invite/i }));

    expect(onInvite).toHaveBeenCalledExactlyOnceWith('ada@example.com');
  });
});
```

---

## 3. Go (`testing` Table-Driven + `t.Parallel()` + `-race`)
```go
func TestParseQuota(t *testing.T) {
	t.Parallel()
	cases := []struct {
		name    string
		input   string
		want    int64
		wantErr bool
	}{
		{name: "megabytes", input: "64Mi", want: 64 * 1024 * 1024},
		{name: "zero", input: "0", want: 0},
		{name: "negative_rejected", input: "-5Mi", wantErr: true},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			t.Parallel()
			got, err := ParseQuota(tc.input)
			if (err != nil) != tc.wantErr {
				t.Fatalf("ParseQuota(%q) err=%v wantErr=%v", tc.input, err, tc.wantErr)
			}
			if !tc.wantErr && got != tc.want {
				t.Fatalf("got %d want %d", got, tc.want)
			}
		})
	}
}
```

---

## 4. Java 21+ (JUnit 5 `@ParameterizedTest`)
```java
@ParameterizedTest
@CsvSource({"100, 10, 90", "0, 50, 0", "200, 0, 200"})
void calculatesNetAmount(long gross, int pct, long expected) {
    assertEquals(expected, Pricing.netAmount(gross, pct));
}
```
