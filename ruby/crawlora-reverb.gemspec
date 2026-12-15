require_relative "lib/crawlora/reverb/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-reverb"
  spec.version = Crawlora::Reverb::VERSION
  spec.summary = "Reverb API client for Crawlora (8 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Reverb API. Access musical instrument listings, categories, shops, and price guides. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=reverb-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-reverb", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-reverb/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
