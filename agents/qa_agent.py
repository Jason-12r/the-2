class QAAgent:
    def run(self, backend):
        print("[QAAgent] 自动测试代码...")
        return {
            "test_status": "passed",
            "coverage": "87%",
            "backend": backend
        }