# Contributing Guide

## How to Contribute

Thank you for your interest in improving Smart Product Knowledge Hub!

## Getting Started

1. **Fork** the repository
2. **Clone** your fork
3. **Create** a feature branch

```bash
git clone https://github.com/yourusername/smart-product-hub.git
cd smart-product-hub
git checkout -b feature/your-feature-name
```

## Development Setup

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
export ANTHROPIC_API_KEY="your-key"
python -m uvicorn main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm start
```

## Code Style

### Python
- Follow PEP 8
- Use type hints
- Write docstrings
- Use 4 spaces for indentation

```python
def example_function(param: str) -> Dict[str, Any]:
    """Brief description of function.
    
    Args:
        param: Description of parameter
        
    Returns:
        Description of return value
    """
    pass
```

### TypeScript/React
- Use TypeScript for type safety
- Use functional components
- Name components with PascalCase
- Use kebab-case for filenames

```typescript
export const ExampleComponent: React.FC<Props> = ({ prop }) => {
  return <div>Example</div>;
};
```

## Testing

### Backend
```bash
cd backend
pytest tests/
```

### Frontend
```bash
cd frontend
npm test
```

## Commit Messages

Follow conventional commits:
```
type(scope): description

body (optional)
```

**Types**: feat, fix, docs, style, refactor, test, chore

**Example**:
```
feat(search): add advanced filtering options

- Implemented date range filters
- Added document type filter
- Updated API endpoint
```

## Pull Request Process

1. **Update** documentation if needed
2. **Add** tests for new features
3. **Ensure** all tests pass locally
4. **Write** clear PR description
5. **Link** related issues
6. **Request** review

## Areas to Contribute

### Easy (First-Time)
- [ ] Documentation improvements
- [ ] Sample documents for knowledge base
- [ ] Bug fixes
- [ ] UI/UX improvements

### Medium
- [ ] New MCP server implementations
- [ ] Performance optimizations
- [ ] Additional embedding models
- [ ] Enhanced error handling

### Advanced
- [ ] LLM model switching (GPT-4, etc.)
- [ ] Distributed search
- [ ] Advanced RAG techniques
- [ ] Security hardening

## Feature Ideas

### Requested Features
1. **User Accounts**: Multi-user support with document access control
2. **Analytics**: Track searches, popular queries, search success rate
3. **Webhooks**: Real-time document updates from sources
4. **API Keys**: For third-party integrations
5. **Export**: Save searches and answers as reports

### Potential MCP Servers
- Google Drive
- Confluence
- Jira
- GitHub Issues
- Linear

## Testing Guidelines

### Unit Tests
```python
import pytest
from backend.rag_pipeline import RAGPipeline

@pytest.fixture
def rag():
    return RAGPipeline()

def test_ingest_document(rag):
    result = rag.ingest_document("test.md")
    assert result["status"] == "success"
```

### Integration Tests
- Test full search pipeline
- Test MCP server connections
- Test API endpoints

## Documentation

### Update These Files When:
- **README.md**: Adding new features
- **ARCHITECTURE.md**: Changing system design
- **API.md**: Adding/modifying endpoints
- **MCP_SETUP.md**: Adding new MCP servers

## Release Process

1. **Version**: Update version in `package.json` and `main.py`
2. **Changelog**: Document changes
3. **Test**: Run full test suite
4. **Tag**: Create git tag
5. **Deploy**: Push to production

## Questions?

- Open an **Issue** for bugs
- Start a **Discussion** for questions
- Check **Existing Issues** before creating new ones

## Code of Conduct

Be respectful, inclusive, and professional. All contributors are expected to follow our [Code of Conduct](CODE_OF_CONDUCT.md).

---

## Recognition

Contributors will be:
- Listed in README.md
- Thanked in release notes
- Highlighted in CONTRIBUTORS.md

Thank you for contributing! 🎉
