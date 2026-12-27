import OpenAI from "openai";
import { Suprsonic } from "suprsonic";

async function main() {
  const domain = process.argv[2] || "stripe.com";
  const sup = new Suprsonic({ apiKey: process.env.SUPRSONIC_API_KEY! });
  const pplx = new OpenAI({
    apiKey: process.env.PERPLEXITY_API_KEY!,
    baseURL: "https://api.perplexity.ai",
  });

  const [company, intel] = await Promise.all([
    sup.call("companies", { domain }),
    sup.call("site-intel", { domain, mode: "tech-stack" }),
  ]);

  const completion = await pplx.chat.completions.create({
    model: "sonar",
    messages: [
      { role: "system", content: "Write a concise B2B technical account brief from the structured company and tech-stack JSON." },
      { role: "user", content: JSON.stringify({ domain, company: company.data, techStack: intel.data }, null, 2) },
    ],
  });
  console.log(completion.choices[0]?.message?.content || "");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
