# Risk Calculator - Formula: RISK = 0.5*H + 0.3*D + 0.2*C
class RiskCalculator:
    def calc(self, directors):
        return sum(d['risk'] for d in directors)/len(directors)
