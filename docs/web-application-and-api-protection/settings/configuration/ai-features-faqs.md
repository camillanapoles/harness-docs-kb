---
title: "ai-features-faqs"
path: /web-application-and-api-protection/settings/configuration/ai-features-faqs.md
depth: 3
in_degree: 2
out_degree: 2
images_b64: 0
---
For the complete documentation index, see . Markdown versions of documentation pages are available by appending `.md` to page URLs.

* * *

Which AI provider platforms does Traceable integrate with?

Traceable’s AI features leverage LLMs powered by Amazon Bedrock on AWS and OpenAI GPT models on Azure. These enterprise-grade platforms ensure robust security, industry-standard compliance, and high reliability. This enables Traceable to deliver AI-driven insights while maintaining the security and privacy of your data.

Where can I see AI-generated insights?

The AI-generated insights are currently visible on the **Issues Detailed View** page, under the label **AI-Generated Insight**. Go to for details.

Does Traceable share my data with third-party AI providers?

No, Traceable does not share any sensitive data with external AI providers. All AI processing is done within secure environments using EULA-compliant models that adhere to strict security and compliance standards.

Does Traceable use my data to train AI models?

No, Traceable does not use your data to train any AI model. All AI features are powered by Amazon Bedrock and Google Gemini, which provide enterprise-grade security and comply with the following standards:
- **Amazon Bedrock**: Compliant with ISO 27001, SOC 1, SOC 2, SOC 3, and GDPR. Your data is not shared with the model provider and is not used to improve foundation models. Go to [Amazon Bedrock FAQs](https://aws.amazon.com/bedrock/faqs/) for details.
- **OpenAI on Azure**: Compliant with ISO 27001, SOC 1, SOC 2, SOC 3, GDPR, and FedRAMP. Your data is processed within Microsoft’s secure Azure environment and is not used to train or improve models. Go to [Azure OpenAI Service Security](https://learn.microsoft.com/en-us/azure/ai-foundry/responsible-ai/openai/data-privacy?tabs=azure-portal) for details.

Using these platforms, Traceable ensures that your data remains private and secure at all times across AWS, GCP, and Azure environments.

How does Traceable prevent the exposure of sensitive data?

Traceable incorporates multiple layers of protection to ensure that sensitive data is never exposed during AI processing. These safeguards include:
- **Data Anonymization**: Before large language models \(LLMs\) process any data, Traceable uses LLM guard to identify and obfuscate sensitive personal information. This ensures data privacy and compliance with industry standards.
- **Access Control Enforcement**: All LLM APIs are protected using role-based access control that limits access to authorized users based on their permissions within the Traceable system.

Has Traceable set rate limits to prevent misuse of the AI features?

Yes, Traceable enforces strict rate limits on all AI-powered queries to prevent misuse, abuse, and unauthorized access. These limits help ensure consistent system performance, efficient resource use, and platform stability. These limits are enforced while providing secure and fair usage of the AI features across users and teams.

Can I disable the AI features?

Yes, if you are an *Account Owner* or have the corresponding permissions, you can disable AI features at any time by navigating to **Settings** → **Configuration** → **AI Features**, and disabling the toggle corresponding to the features you wish to disable.

| [Previous Ask AI](../../../web-application-and-api-protection/settings/configuration/ask-ai.md) | [Next Deployment](../../../web-application-and-api-protection/settings/deployment.md) |

Last updated 1 month ago

Was this helpful?