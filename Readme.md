## To Do 🚧未完成


## Done

### babelquarto

#### Installation
```
install.packages(
  "babelquarto",
  repos = c(
    "https://ropensci.r-universe.dev",
    "https://cloud.r-project.org"
  )
)
```

#### Register languages 

Open R from your Quarto project's root directory.

First, register English as the main language:

```
babelquarto::register_main_language(
  main_language = "en"
)
```

Then register Traditional Chinese:

babelquarto::register_further_languages(
  further_languages = c("zh-TW")
)

These are the official functions intended for converting an existing Quarto project.