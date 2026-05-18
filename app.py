from core.orchestrator import SoftwareOrchestrator

if __name__ == "__main__":
    idea = "开发一个AI学习平台"

    orchestrator = SoftwareOrchestrator()
    result = orchestrator.run(idea)

    print("\n========= DEPLOY RESULT =========\n")
    print(result)