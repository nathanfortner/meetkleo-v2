const LOCALE_MAP = {
  German: 'de',
  Italian: 'it',
  Spanish: 'es',
  Ukrainian: 'uk'
};

export function buildDeepLink(lessonID, lessonType, lessonLanguage) {
  const locale = LOCALE_MAP[lessonLanguage] || 'de';
  const type = (lessonType === 'Vocabulary' || lessonType === 'Vocabulary_Show') ? 'vocab' : 'video';
  return `https://www.meetkleo.com/app/open?id=${lessonID}&type=${type}&locale=${locale}`;
}
