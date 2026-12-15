require "json"
require "net/http"
require "uri"

module Crawlora
  module Reverb
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"reverb-categories": {"bodyParam": null, "bodyRequired": false, "id": "reverb-categories", "method": "GET", "params": [], "path": "/reverb/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "reverb-listing": {"bodyParam": null, "bodyRequired": false, "id": "reverb-listing", "method": "GET", "params": [{"description": "Listing id, from a search result's own listings[].id field", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 36356670}], "path": "/reverb/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-makes": {"bodyParam": null, "bodyRequired": false, "id": "reverb-makes", "method": "GET", "params": [], "path": "/reverb/makes", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "reverb-price-guide": {"bodyParam": null, "bodyRequired": false, "id": "reverb-price-guide", "method": "GET", "params": [{"description": "Model slug, from reverb-price-guide-search's own models[].slug field", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "fender-american-professional-ii-stratocaster"}, {"description": "Specific finish/year variant id, from this model's own canonical_products[].id field", "in": "query", "name": "canonical_product_id", "type": "string", "x-example": "320883"}, {"description": "Price Guide condition filter", "enum": ["mint", "excellent", "very-good", "good", "fair", "poor"], "in": "query", "name": "condition", "type": "string", "x-example": "excellent"}, {"description": "Date-range window, defaults to years_1", "enum": ["months_6", "years_1", "years_2"], "in": "query", "name": "range", "type": "string", "x-example": "years_1"}, {"description": "Recent sales to return, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/price-guide", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "canonical_product_id", "type": "string"}, {"enum": ["mint", "excellent", "very-good", "good", "fair", "poor"], "in": "query", "name": "condition", "type": "string"}, {"enum": ["months_6", "years_1", "years_2"], "in": "query", "name": "range", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-price-guide-search": {"bodyParam": null, "bodyRequired": false, "id": "reverb-price-guide-search", "method": "GET", "params": [{"description": "Free-text brand/model search query", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "fender stratocaster"}, {"description": "Results to return, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/price-guide-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-search": {"bodyParam": null, "bodyRequired": false, "id": "reverb-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "query", "type": "string", "x-example": "fender stratocaster"}, {"description": "Category facet filter, from reverb-categories' own categories[].slug field -- pass together with product_type from the same entry", "in": "query", "name": "category", "type": "string", "x-example": "amp-covers"}, {"description": "Product-type filter", "enum": ["accessories", "acoustic-guitars", "amps", "band-and-orchestra", "bass-guitars", "dj-and-lighting-gear", "drums-and-percussion", "effects-and-pedals", "electric-guitars", "folk-instruments", "home-audio", "keyboards-and-synths", "parts", "pro-audio"], "in": "query", "name": "product_type", "type": "string", "x-example": "accessories"}, {"description": "Manufacturer name filter, from reverb-makes' own makes[] field", "in": "query", "name": "make", "type": "string", "x-example": "Fender"}, {"description": "Minimum price (inclusive), in USD", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Maximum price (inclusive), in USD", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 50 (the upstream's own silent cap)", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["accessories", "acoustic-guitars", "amps", "band-and-orchestra", "bass-guitars", "dj-and-lighting-gear", "drums-and-percussion", "effects-and-pedals", "electric-guitars", "folk-instruments", "home-audio", "keyboards-and-synths", "parts", "pro-audio"], "in": "query", "name": "product_type", "type": "string"}, {"in": "query", "name": "make", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-shop": {"bodyParam": null, "bodyRequired": false, "id": "reverb-shop", "method": "GET", "params": [{"description": "Shop slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "mtsmusic"}, {"description": "Free-text filter scoping the shop's own listings sub-page", "in": "query", "name": "query", "type": "string", "x-example": "pickup"}, {"description": "One-based page number for the shop's listings, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Listings per page, defaults to 24, maximum 50", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/reverb/shop", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "reverb-shop-feedback": {"bodyParam": null, "bodyRequired": false, "id": "reverb-shop-feedback", "method": "GET", "params": [{"description": "Shop slug", "in": "query", "name": "slug", "required": true, "type": "string", "x-example": "mtsmusic"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/reverb/shop-feedback", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "slug", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["reverb-categories", "reverb-listing", "reverb-makes", "reverb-price-guide", "reverb-price-guide-search", "reverb-search", "reverb-shop", "reverb-shop-feedback"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-reverb-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-categories', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-listing', params, response_type: response_type)
      end
      define_method('makes') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-makes', params, response_type: response_type)
      end
      define_method('price_guide') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-price-guide', params, response_type: response_type)
      end
      define_method('price_guide_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-price-guide-search', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-search', params, response_type: response_type)
      end
      define_method('shop') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-shop', params, response_type: response_type)
      end
      define_method('shop_feedback') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('reverb-shop-feedback', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
