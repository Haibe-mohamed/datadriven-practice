def filter_new_resumes(urls: list[str], existing_ids: set[str]) -> list[list[str]]:
  
  known = set(existing_ids)
  result = []

  for url in urls:
    slug = url.rstrip("/").rsplit("/", 1)[-1]
    name_prefix, id_ = slug.rsplit("_", 1)
    if id_ not in known:
      result.append([name_prefix, id_])

  return result


urls = [
  "https://resumes.io/john_doe_123",
  "https://resumes.io/jane_smith_456",
  "https://resumes.io/bob_789",
]
existing_ids = {"456"}
print(filter_new_resumes(urls, existing_ids))

  
