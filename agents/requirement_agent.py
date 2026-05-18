class RequirementAgent:
    def run(self, idea):
        print("[RequirementAgent] 分析产品需求...")
        return {
            "idea": idea,
            "features": [
                "登录系统",
                "AI问答",
                "学习推荐"
            ]
        }