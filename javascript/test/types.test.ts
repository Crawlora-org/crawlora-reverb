import { ReverbClient } from "../src/index.js";

const client = new ReverbClient({ apiKey: "test-key" });
void client.listing({"id": 1});
void client.request("reverb-listing", {"id": 1});
const streamResponse: Promise<Response> = client.request("reverb-listing", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("reverb-listing", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.listing({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("reverb-listing", {"id": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("reverb-listing", {"id": 1}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("reverb-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.listing();
