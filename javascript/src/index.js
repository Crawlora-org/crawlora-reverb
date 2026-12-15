import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class ReverbClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-reverb-js/0.1.0" });
    this["categories"] = (...args) => this.request("reverb-categories", ...args);
    this["listing"] = (...args) => this.request("reverb-listing", ...args);
    this["makes"] = (...args) => this.request("reverb-makes", ...args);
    this["priceGuide"] = (...args) => this.request("reverb-price-guide", ...args);
    this["priceGuideSearch"] = (...args) => this.request("reverb-price-guide-search", ...args);
    this["search"] = (...args) => this.request("reverb-search", ...args);
    this["shop"] = (...args) => this.request("reverb-shop", ...args);
    this["shopFeedback"] = (...args) => this.request("reverb-shop-feedback", ...args);
  }
}

export { ReverbClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default ReverbClient;
