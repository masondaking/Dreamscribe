from pathlib import Path
path = Path("src/pages/Workspace/StoryBuilderPage.tsx")
text = path.read_text()
pattern = "  }, [prompt, activeDraftId, updateDraft]);\r\n  \r\n  \r\n  \r\n  const activeContent"
replacement = "  }, [prompt, activeDraftId, updateDraft]);\r\n\r\n  useEffect(() => {\r\n    if (!memoryDraftId) return;\r\n    if (!activeDraftId or activeDraftId != memoryDraftId) return;\r\n    base = memoryBaseContent.current or \"\"\r\n    next_content = base + (\"\n\n\" + memoryInput if memoryInput else \"\")\r\n    updateDraft(activeDraftId, { content: next_content });\r\n  }, [memoryInput, memoryDraftId, activeDraftId, updateDraft]);\r\n\r\n  const activeContent"
if pattern not in text:
    raise SystemExit('pattern not found')
text = text.replace(pattern, replacement)
path.write_text(text)
