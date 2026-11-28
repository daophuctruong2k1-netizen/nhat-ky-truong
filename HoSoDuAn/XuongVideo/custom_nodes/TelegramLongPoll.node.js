'use strict';
// Nhan tin Telegram bang long polling, khong can dia chi cong khai.
// Token lay tu Credentials cua n8n, khong ghi ra file hay log.

class TelegramLongPoll {
	description = {
		displayName: 'Telegram Long Poll',
		name: 'telegramLongPoll',
		icon: 'fa:paper-plane',
		group: ['trigger'],
		version: 1,
		description: 'Nhan tin Telegram khi n8n chay trong may (khong can webhook)',
		defaults: { name: 'Telegram Long Poll' },
		inputs: [],
		outputs: ['main'],
		credentials: [{ name: 'telegramApi', required: true }],
		properties: [],
	};

	async trigger() {
		const layBase = async () => {
			const creds = await this.getCredentials('telegramApi');
			return `${String(creds.baseUrl || 'https://api.telegram.org').replace(/\/$/, '')}/bot${creds.accessToken}`;
		};
		let base = await layBase();
		let dung = false;
		let offset;
		let controller;

		const cho = (ms) => new Promise((r) => setTimeout(r, ms));

		const vong = async () => {
			try {
				await fetch(`${base}/deleteWebhook`);
			} catch {}
			while (!dung) {
				try {
					controller = new AbortController();
					const qs = new URLSearchParams({ timeout: '25', allowed_updates: '["message","callback_query"]' });
					if (offset !== undefined) qs.set('offset', String(offset));
					const res = await fetch(`${base}/getUpdates?${qs}`, { signal: controller.signal });
					const body = await res.json();
					if (!body.ok) {
						// Sai token hoac bi xung dot: cho lau hon, khong ghi URL vao log.
						// Doc lai credential de token moi co hieu luc ma khong can khoi dong lai.
						await cho(30000);
						base = await layBase();
						continue;
					}
					for (const u of body.result) {
						offset = u.update_id + 1;
						this.emit([this.helpers.returnJsonArray([u])]);
					}
				} catch {
					if (!dung) await cho(5000);
				}
			}
		};
		vong();

		return {
			closeFunction: async () => {
				dung = true;
				if (controller) controller.abort();
			},
		};
	}
}

exports.TelegramLongPoll = TelegramLongPoll;
