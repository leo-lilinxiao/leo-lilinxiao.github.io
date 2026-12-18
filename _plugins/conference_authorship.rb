module Jekyll
  class ConferenceAuthorship < Scholar::BibliographyTag
    def render(context)
      set_context_to(context)
      update_dependency_tree

      venues = Hash.new(0)
      lead_count = 0
      # The bibliography is sorted by timeline_date ascending. Show recent venues first.
      entries.reverse_each do |paper|
        next unless paper.type == :inproceedings

        venue = paper[:abbr].to_s
        raise "Missing conference abbreviation for #{paper.key}" if venue.empty?
        venues[venue] += 1

        position = Integer(paper[:author_position].to_s)
        author = paper.author[position - 1]
        unless position.positive? && author && config['first_name'].include?(author.first.to_s) &&
               config['last_name'].include?(author.last.to_s.delete('*∗†‡§¶‖&^'))
          raise "Incorrect author_position for #{paper.key}"
        end

        # An asterisk on other authors alone does not make this paper co-first.
        shared_first = paper.author[0].last.to_s.match?(/[*∗]/) && author.last.to_s.match?(/[*∗]/)
        lead_count += 1 if position == 1 || shared_first
      end

      context['conference_authorship'] = {
        'venues' => venues,
        'lead_count' => lead_count
      }
      ''
    end
  end
end

Liquid::Template.register_tag('conference_authorship', Jekyll::ConferenceAuthorship)
