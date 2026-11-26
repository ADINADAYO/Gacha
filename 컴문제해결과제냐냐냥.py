import random


class Gacha:

  def __init__(self):
    self.count = 0
    self.pickup = False

  def roll(self):
    self.count += 1

    if self.count >= 90:
      return self.confirm(is_hard_pity=True)

    if self.count < 75:
      base_rate = 0.006
    else:
      base_rate = 0.006 + (self.count - 74) * 0.06

    if random.random() < base_rate:
      return self.confirm(is_hard_pity=False)

    if random.random() < 0.051:
      return '4성 [영웅]'

    return '3성 [희귀]'

  def confirm(self, is_hard_pity):
    self.count = 0

    if self.pickup:
      self.pickup = False
      return '5성 [픽업 성공 (확정)]'
    else:
      if random.random() < 0.5:
        return '5성 [픽업 성공]'
      else:
        self.pickup = True
        return '5성 [픽뚫 (일반 5성)]'

  def run(self, total_pulls):
    results = {
        '5성 [픽업 성공]': 0,
        '5성 [픽업 성공 (확정)]': 0,
        '5성 [픽뚫 (일반 5성)]': 0,
        '4성 [영웅]': 0,
        '3성 [희귀]': 0,
    }

    for _ in range(total_pulls):
      result = self.roll()
      results[result] += 1

    return results


if __name__ == '__main__':
  sim = Gacha()

  while True:
    try:
      total_pulls = int(input())
      if total_pulls <= 0:
        continue
      break
    except ValueError:
      continue

  results = sim.run(total_pulls)

  total_five_star = (
      results['5성 [픽업 성공]']
      + results['5성 [픽업 성공 (확정)]']
      + results['5성 [픽뚫 (일반 5성)]']
  )

  for key, count_val in results.items():
    print(f'{key}: {count_val} ({(count_val/total_pulls)*100:.2f}%)')

  print(f'5성 총 획득: {total_five_star}')
  if total_five_star > 0:
    print(f'평균 획득 주기: {total_pulls / total_five_star:.1f}')